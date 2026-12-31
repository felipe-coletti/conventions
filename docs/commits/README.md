# Commits

Commits follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).

- Messages are in English, whatever the language of the repository or of the conversation.
- One line is enough. Use a body only for what the line cannot say, such as a breaking change.

## Format

```
<type>(<scope>): <description>

[body]

[footer]
```

- `type` is required. `scope` is optional.
- `description` starts in lowercase, is imperative ("add", not "added") and has no trailing period. Proper names and acronyms keep their spelling, as [Writing](../writing#capitals) says: "publish to PyPI", "add the Koji lexer".
- `body` explains what changed and why, when it is not obvious.
- `footer` holds `BREAKING CHANGE:` notes and issue references.

## Types

| Type | Use for |
| --- | --- |
| `feat` | A new feature |
| `fix` | A bug fix |
| `docs` | Documentation only |
| `style` | Formatting, whitespace; no change in behavior |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `perf` | Performance improvement |
| `test` | Adding or fixing tests |
| `build` | Build system or dependencies |
| `ci` | CI configuration |
| `chore` | Maintenance that does not touch source or tests |
| `revert` | Reverting a previous commit |

## Breaking changes

Add `!` after the type or scope and describe it in the footer:

```
feat(api)!: remove v1 endpoints

BREAKING CHANGE: clients must migrate to /v2.
```

## Authorship

- The author of a commit is the person responsible for the repository, with the name and e-mail that person uses in its history. Agents commit with that identity as both author and committer and never with a name of their own, a generic one or one configured for the agent. `--author` alone is not enough: it leaves the committer configured for the agent.

  ```
  git -c user.name="<name>" -c user.email="<e-mail>" commit -m "<message>"
  ```

- When the history doesn't show that identity, agents ask for it instead of making one up.
- Agents don't add themselves as co-authors (`Co-authored-by:`) or sign commits in their own name, in any repository. Where a project asks how a contribution was made, the pull request says it.

## Pull requests

The title of a pull request follows the format of a commit message, since the merge commit takes it.

- **One commit:** its message is the title.
- **Several commits:** the title sums them up, with the type of the change that matters most to whoever uses the project. A breaking change keeps its `!`.
- **The merge commit:** its message is the title, followed by the number of the pull request, instead of the default "Merge pull request #n from …".

```
ci: give up on a stalled apt mirror instead of waiting out the job (#45)
docs: follow the writing rules (#44)
```

## Examples

```
docs: add LICENSE
feat(auth): add login form
fix(nav): close menu on outside click
refactor: extract form validation into its own script
```
