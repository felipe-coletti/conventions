# Game folder structure

## Basic

For desktop games in Python 3.13 with [pygame-ce](https://pyga.me). [`templates/001-basic`](templates/001-basic) is the smallest project that starts right: a window, a loop, a world with a placeholder in it, tests and a build. It is not a game: copy it, replace `World` and the names (`TITLE` in `src/settings.py`, `NAME` in `scripts/build.py`).

```
main-folder/
├── .github/workflows/ # Tests on every change, executables on every release
├── assets/ # Everything the game loads: images, sounds...
│   ├── images/ # .jpg, .png...
│   │   └── ...
│   └── ...
├── scripts/
│   ├── build.py # Builds the executable
│   └── ...
├── src/ # Source files
│   ├── game.py # The window, the loop and the events
│   ├── resources.py # Where the assets are
│   ├── settings.py # The constants of the game
│   ├── world.py # The rules, without pygame
│   └── ...
├── tests/
│   └── ...
├── main.py # Starts the game
├── requirements.txt # What the game runs on
├── requirements-build.txt # What builds the executable
├── requirements-dev.txt # What checks the code
└── ruff.toml # What is checked
```

```bash
pip install -r requirements.txt -r requirements-dev.txt
python main.py
python -m unittest
ruff check
ruff format --check
```

`python main.py <seed>` plays the game of a seed again; the window's title shows the seed.

## Decisions

- **The world doesn't know pygame:** the rules live in `src/world.py` and take the seed and the time as parameters, as [Coding](../../coding/README.md#dependencies-point-inward) asks. They are tested without a window.
- **Fixed time step:** the world always advances by the same step, however long a frame takes. With the time of each frame, the same seed would give a different game on each computer. A player's input is not recorded, so a seed alone repeats only what doesn't depend on it.
- **One place for the paths:** the game finds its files through `ROOT` in `src/resources.py`, never relative to the folder it is run from. An executable made by PyInstaller unpacks its files to a temporary folder, `sys._MEIPASS`; a path that ignores it works in development and fails for whoever downloads the game.
- **Pinned dependencies:** the requirements hold an exact version and its hashes. PyInstaller only builds the game and ruff only checks it, so both stay out of what the game runs on.
- **Checked by a machine:** CI runs ruff along with the tests. It checks names, the docs of public functions, silent exceptions and format, so a review doesn't have to.

## Executable

```bash
pip install -r requirements.txt -r requirements-build.txt
python scripts/build.py <version>
```

PyInstaller builds only for the system it runs on. The release workflow runs it on Windows, macOS and Linux and attaches a zip for each to a published release. The executables are not signed: Windows and macOS warn the first time one is opened. A new folder read by the game at run time goes into `DATA` in `scripts/build.py`.

## Ready-made parts

Parts such as characters and menus are code to reuse, not conventions. They live in [game-kit](https://github.com/felipe-coletti/game-kit), with their own tests and versions.
