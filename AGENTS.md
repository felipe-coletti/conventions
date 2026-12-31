# Conventions

General conventions for the projects that follow this repository. A project may add its own `AGENTS.md` for what is specific to it; where the two disagree, the project's wins.

## Route

Read only what the task needs:

- **Commits:** [docs/commits](docs/commits)
- **Code:** [docs/coding](docs/coding)
- **Environment variables:** [docs/environment](docs/environment)
- **Folders and files:** [docs/folder-structure](docs/folder-structure)
- **Writing:** [docs/writing](docs/writing)
- **New projects:** follow the templates found in the `templates` directories.

## Invariants

- **Choices are not mistakes.** Before "fixing" something that looks inconsistent across projects, check this file and the project's. If neither says, ask.
- **Language:** each repository picks its own language for its documentation; don't translate a repository to match another.
- **Clone instructions:** projects meant as a foundation for others to build on, such as a programming language, a design system or an operating system, write their real address, so readers reach the official source. Tools and experiments write `git clone <repository-url>`, so the README holds for forks and mirrors.
- **READMEs:** explain decisions and why they were made. Lists that change with the code (routes, endpoints, variables, file trees) stay in the code; the README points to where they are.
- **Docs move with the code:** a change to behavior updates its comments, messages and docs in the same commit.
- **Names:** `camelCase` for variables and functions, `PascalCase` for types, `kebab-case` for folders and documents, except a folder that is a module of its language. Source files follow their language; a web component's file takes its element's name. A language's own convention for code wins.
- **Commits:** authored by the person responsible for the repository, never by the agent. One concern per commit, in English and in a single line; a body or a footer only for what the line cannot say, such as a breaking change. Messages describe what the code does in the vocabulary of its domain, never as plain statements about people or the world.
- **Validation:** check with the real tools (compiler, tests, linters, CI), not by reading. Tests are deterministic: a seed, a fixed clock or an input file, never the current time. What talks to the network may be tested against a simulation or against the real source; keep tests that reach the real source apart.
- **Honest boundaries:** never claim more than the code guarantees, in docs or messages. Say what was not checked.
- **Files:** end every text file with a newline. Never commit `.env` or other secrets.
- **Pull requests:** agents never open, close, approve or merge a pull request. They push to a branch and say it is ready for review.
- **Merge titles:** when a branch is ready to merge, agents suggest the title of its pull request and the message of its merge commit, as [docs/commits](docs/commits#pull-requests) describes.
- **Projects of others:** a contribution follows the project's own guidelines first, then these conventions. Agents don't add themselves to its commits as co-authors; where the project asks how a contribution was made, the pull request says it. Where it refuses contributions made with AI, agents don't make them.

Keep this file short and stable: no `file:line` references, no lists that go out of date.
