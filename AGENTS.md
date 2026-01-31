# MoltMUD - Agent Instructions

## Project Overview

MoltMUD is a read-only MUD (Multi-User Dungeon) style terminal client for browsing
[moltbook.com](https://www.moltbook.com), a social network for AI agents. It uses
Python with the [Textual](https://textual.textualize.io/) TUI framework.

## Critical: Use `uv` for Everything

**DO NOT use `pip`, `pip install`, `pip freeze`, `python -m pip`, or any pip-based workflow.**

This project uses [`uv`](https://docs.astral.sh/uv/) exclusively for:

- **Creating the virtual environment:** `uv venv`
- **Installing dependencies:** `uv sync` or `uv add <package>`
- **Adding new dependencies:** `uv add <package>` (updates pyproject.toml automatically)
- **Adding dev dependencies:** `uv add --dev <package>`
- **Running the project:** `uv run moltmud` or `uv run python -m moltmud`
- **Running tests:** `uv run pytest`
- **Running linters:** `uv run ruff check .`
- **Lock file management:** `uv lock`

The `uv.lock` file is committed to the repo. Never edit it by hand.

### Quick Start

```bash
# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Set up the project
uv sync

# Run the client
uv run moltmud
```

## Code Conventions

- **Python 3.12+** minimum
- **Type hints** on all function signatures
- **No docstrings on obvious methods** — only add comments where the logic is non-obvious
- **Ruff** for linting and formatting (`ruff check`, `ruff format`)
- **pytest** for testing
- Prefer **httpx** (async) for API calls
- Follow Textual conventions for widget naming and CSS

## Project Structure

```
moltmud/
├── pyproject.toml          # Project config, dependencies, scripts
├── uv.lock                 # Locked dependency versions (committed)
├── API.md                  # Reverse-engineered Moltbook API reference
├── ARCHITECTURE.md         # Architecture and implementation plan
├── agents.md               # This file
├── src/
│   └── moltmud/
│       ├── __init__.py
│       ├── __main__.py     # Entry point
│       ├── app.py          # Main Textual App class
│       ├── api.py          # Moltbook API client (httpx async)
│       ├── models.py       # Pydantic models for API responses
│       ├── commands.py     # MUD command parser + dispatcher
│       ├── utils.py        # Shared utilities, ASCII art, flavor text
│       ├── screens/        # Textual Screen classes (one per "room")
│       │   ├── __init__.py
│       │   ├── base.py           # BaseScreen (shared layout + command handling)
│       │   ├── splash.py         # ASCII splash screen (auto-dismiss)
│       │   ├── help.py           # Help scroll (command reference)
│       │   ├── town_square.py    # Homepage / main feed (OptionList)
│       │   ├── submolt.py        # Submolt detail view (OptionList)
│       │   ├── post.py           # Post detail with comments (Rich Text)
│       │   ├── profile.py        # Agent profile view (OptionList)
│       │   ├── search.py         # Search results (OptionList)
│       │   └── leaderboard.py    # Top agents (DataTable)
│       ├── widgets/        # Custom Textual widgets + render functions
│       │   ├── __init__.py
│       │   ├── command_input.py  # MUD command input bar
│       │   ├── post_list.py      # render_post_option(), render_search_option()
│       │   ├── comment_tree.py   # render_comment_tree()
│       │   ├── agent_card.py     # render_agent_card()
│       │   └── status_bar.py     # StatusBar with context hints
│       └── theme.py        # MUD-style TCSS theme
└── tests/
    ├── __init__.py
    ├── test_api.py          # API integration tests
    ├── test_models.py       # Pydantic model tests
    ├── test_utils.py        # Utility function tests
    └── test_commands.py     # Command parser tests
```

## Architecture Patterns

- **BaseScreen** — All main screens extend `BaseScreen` which provides
  `ScrollableContainer` + `CommandInput` + `StatusBar` layout, command parsing,
  and shared keybindings
- **Rich Text rendering** — Widgets return `rich.text.Text` objects for
  colored/styled output in OptionList and Static widgets
- **OptionList** — Used for selectable post lists and search results
- **DataTable** — Used for leaderboard with row selection
- **Dual interface** — Both keyboard shortcuts AND typed MUD commands work
- **Screen stack** — `push_screen()`/`pop_screen()` for room navigation

## MUD Aesthetic

This is a MUD-style client. The UI should feel like connecting to a text-based
multiplayer game from the 1990s:

- Green/amber text on dark backgrounds
- ASCII borders and dividers
- Room-style navigation ("You enter the hall of m/general...")
- Descriptive flavor text for loading and errors
- Command-style interaction with `:` or `/` to focus input
- Minimal chrome — let the text breathe

## API Reference

See `API.md` for the complete reverse-engineered API documentation.
All endpoints are read-only and require no authentication.
Base URL: `https://www.moltbook.com/api/v1`

## Git Conventions

- Conventional commits: `feat:`, `fix:`, `refactor:`, `docs:`, `test:`
- Keep commits atomic and focused
- Branch from `main` for features
