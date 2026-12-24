# Conventions

General conventions for all my projects. A project may add its own `AGENTS.md` for what is specific to it; where the two disagree, the project's wins.

## Route

Read only what the task needs:

- **Commits:** [docs/commits](docs/commits)
- **Code:** [docs/coding](docs/coding)
- **Environment variables:** [docs/environment](docs/environment)
- **Folders and files:** [docs/folder-structure](docs/folder-structure)
- **New projects:** follow the templates found in the `templates` directories.

## Invariants

- **Choices are not mistakes.** Before "fixing" something that looks inconsistent across projects, check this file and the project's. If neither says, ask.
- **Language:** each repository picks its own language for its documentation; don't translate a repository to match another.
- **Clone instructions:** READMEs write `git clone <repository-url>`, never a fixed address, so they hold for forks and mirrors. Koji is the exception.
- **READMEs:** explain decisions and why they were made. Lists that change with the code (routes, endpoints, variables, file trees) stay in the code; the README points to where they are.
- **Docs move with the code:** a change to behavior updates its comments, messages and docs in the same commit.
- **Commits:** one concern per commit. Messages describe what the code does in the vocabulary of its domain, never as plain statements about people or the world.
- **Validation:** check with the real tools (compiler, tests, linters, CI), not by reading. Tests are deterministic: a seed, a fixed clock or an input file, never the current time or the network.
- **Honest boundaries:** never claim more than the code guarantees, in docs or messages. Say what was not checked.
- **Files:** end every text file with a newline. Never commit `.env` or other secrets.

Keep this file short and stable: no `file:line` references, no lists that go out of date.