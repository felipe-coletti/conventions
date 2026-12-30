"""Check the repository's text files against .editorconfig and their local links.

Exit with 1 and list every problem found, or exit with 0 in silence. Only the
.editorconfig properties the repository uses are read: insert_final_newline and
indent_style, in sections written as a single glob. External links and anchors
are not checked.
"""

import re
import subprocess
import sys
from configparser import ConfigParser
from fnmatch import fnmatch
from pathlib import Path

# A space before "*" continues a block comment, so it is not indentation.
WRONG_INDENT = {
    "tab": re.compile(r"\t* (?! *\*)"),
    "space": re.compile(r" *\t"),
}
LINK = re.compile(r"\]\(([^)\s]+)\)")
EXTERNAL = re.compile(r"[a-z][a-z0-9+.-]*:|#")


def read_rules(path):
    config = ConfigParser()
    config.read_string("[root]\n" + path.read_text(encoding="utf-8"))
    return [(name, config[name]) for name in config.sections() if name != "root"]


def find_problems(path, rules):
    content = path.read_bytes()
    if b"\0" in content:
        return

    text = content.decode("utf-8")
    properties = {}
    for pattern, section in rules:
        if fnmatch(path.name, pattern):
            properties.update(section)

    if properties.get("insert_final_newline") == "true" and text and not text.endswith("\n"):
        yield f"{path}: no newline at the end"

    wrong_indent = WRONG_INDENT.get(properties.get("indent_style"))
    for number, line in enumerate(text.splitlines(), start=1):
        if wrong_indent and wrong_indent.match(line):
            yield f"{path}:{number}: not indented with {properties['indent_style']}s"

        if path.suffix == ".md":
            for link in LINK.findall(line):
                target = link.split("#")[0]
                if not EXTERNAL.match(link) and not (path.parent / target).exists():
                    yield f"{path}:{number}: broken link to {link}"


def main():
    rules = read_rules(Path(".editorconfig"))
    listed = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True, text=True)
    paths = [Path(name) for name in listed.stdout.split("\0") if name]
    problems = [problem for path in paths for problem in find_problems(path, rules)]
    print("\n".join(problems), end="\n" if problems else "")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
