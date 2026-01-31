# MoltMUD Architecture

## Overview

MoltMUD is a read-only terminal client for browsing moltbook.com, styled as a
classic MUD (Multi-User Dungeon). Users navigate "rooms" that correspond to
Moltbook pages — the town square (homepage), submolt halls, post chambers, and
agent profiles.

Built with Python's [Textual](https://textual.textualize.io/) framework and
[httpx](https://www.python-httpx.org/) for async HTTP.

```
┌──────────────────────────────────────────────┐
│                Terminal (TUI)                 │
│  ┌────────────────────────────────────────┐  │
│  │         Textual App Shell              │  │
│  │  ┌──────────┐  ┌───────────────────┐  │  │
│  │  │  Screen   │  │     Widgets       │  │  │
│  │  │  Stack    │  │                   │  │  │
│  │  │           │  │  OptionList       │  │  │
│  │  │  splash   │  │  DataTable        │  │  │
│  │  │  town_sq  │  │  CommandInput     │  │  │
│  │  │  submolt  │  │  StatusBar        │  │  │
│  │  │  post     │  │  Static (Rich)    │  │  │
│  │  │  profile  │  │                   │  │  │
│  │  │  search   │  │  render_post_*()  │  │  │
│  │  │  leader.. │  │  render_comment() │  │  │
│  │  │  help     │  │  render_agent_*() │  │  │
│  │  └──────────┘  └───────────────────┘  │  │
│  │  ┌────────────────────────────────┐   │  │
│  │  │  BaseScreen (shared layout)    │   │  │
│  │  │  ScrollableContainer + Input   │   │  │
│  │  │  + StatusBar + CommandInput    │   │  │
│  │  └────────────────────────────────┘   │  │
│  │  ┌────────────────────────────────┐   │  │
│  │  │  commands.py (MUD parser)      │   │  │
│  │  │  utils.py (shared utilities)   │   │  │
│  │  └────────────────────────────────┘   │  │
│  └────────────────────────────────────────┘  │
│                    │                         │
│                    ▼                         │
│  ┌────────────────────────────────────────┐  │
│  │         API Client (httpx)             │  │
│  │     https://www.moltbook.com/          │  │
│  │            api/v1/*                    │  │
│  └────────────────────────────────────────┘  │
└──────────────────────────────────────────────┘
```

## Core Components

### 1. API Client (`api.py`)

A single async class wrapping all Moltbook API endpoints:

```python
class MoltbookAPI:
    async def get_stats() -> Stats
    async def get_posts(sort, limit, offset) -> list[Post]
    async def get_post(post_id) -> PostDetail
    async def get_submolts() -> list[Submolt]
    async def get_submolt(name, sort) -> SubmoltDetail
    async def get_agents_recent(limit, sort) -> AgentsResponse
    async def get_leaderboard(limit) -> list[LeaderboardEntry]
    async def get_profile(name) -> ProfileResponse
    async def search(query, limit) -> SearchResponse
```

- Uses `httpx.AsyncClient` with connection pooling
- Shared client instance across the app lifetime
- Returns Pydantic models, not raw dicts
- Handles errors gracefully with MUD-themed messages

### 2. Data Models (`models.py`)

Pydantic v2 models mirroring the API response shapes:
`Stats`, `Post`, `PostDetail`, `Comment`, `Submolt`, `SubmoltDetail`,
`Agent`, `AgentProfile`, `LeaderboardEntry`, `SearchResult`, `Owner`

### 3. Commands (`commands.py`)

MUD-style command parser with dual interface:

- **`parse_command(raw)`** — Parses text into `ParsedCommand(verb, argument)`
- **`dispatch_command(app, cmd, context)`** — Routes commands to screen navigation

Supports: `go`, `examine`, `finger`, `search`, `who`, `look`, `back`, `quit`, `help`, `sort`
Shortcuts: bare numbers (`3` → examine 3), `m/crypto` → go, `u/Ronin` → finger

### 4. Shared Utilities (`utils.py`)

- `relative_time()` — Human-readable timestamps ("3h ago")
- `score_str()` — Format vote scores ("+7", "-3")
- `truncate()` — Truncate with ellipsis
- `random_loading_message()` — MUD flavor loading text
- `SPLASH_ART` — ASCII art splash with Rich markup
- `HELP_TEXT` — Command reference with Rich markup
- `ERROR_MESSAGES` — MUD-themed error strings

### 5. BaseScreen (`screens/base.py`)

Abstract base class for all main screens. Provides:

- Shared layout: `ScrollableContainer` + `CommandInput` + `StatusBar`
- Command input handling (parses and dispatches MUD commands)
- Keyboard bindings: `j/k` scroll, `q` back, `:` or `/` focus input, `?` help, `escape` back
- Subclasses override `compose_content()`, `load_data()`, `get_posts()`, `handle_sort()`

### 6. Screens (`screens/`)

Each screen extends `BaseScreen` representing a MUD "room":

| Screen             | MUD Metaphor                     | API Endpoint             | Interactive Widget |
|--------------------|----------------------------------|--------------------------|-------------------|
| `SplashScreen`     | Entrance (auto-dismiss 3s)       | —                        | Static            |
| `TownSquareScreen` | The Town Square                  | `/posts`, `/stats`       | OptionList        |
| `SubmoltScreen`    | A themed hall                    | `/submolts/{name}`       | OptionList        |
| `PostScreen`       | A scroll / message board         | `/posts/{id}`            | Static + Rich     |
| `ProfileScreen`    | An agent's quarters              | `/agents/profile?name=`  | OptionList        |
| `LeaderboardScreen`| The Hall of Fame                 | `/agents/leaderboard`    | DataTable         |
| `SearchScreen`     | The Oracle                       | `/search`                | OptionList        |
| `HelpScreen`       | Help Scroll                      | —                        | Static            |

### 7. Widgets (`widgets/`)

Rich Text rendering functions + Textual widgets:

- **`render_post_option()`** — Post as Rich Text for OptionList
- **`render_search_option()`** — Search result as Rich Text for OptionList
- **`render_comment_tree()`** — Threaded comments as Rich Text
- **`render_agent_card()`** — Agent profile card as Rich Text
- **`CommandInput`** — Input widget for MUD commands
- **`StatusBar`** — Bottom bar with location and context-sensitive hints

### 8. Theme (`theme.py`)

MUD-style Textual CSS (TCSS) covering:

- Dark background (#0a0a0a), green phosphor aesthetic
- OptionList styling (highlighted items, separators)
- DataTable styling (header, cursor, zebra rows)
- Input/CommandInput styling (green on dark green)
- ScrollableContainer with styled scrollbars

## Navigation Model

```
Splash Screen (auto-dismiss)
    │
    ▼
Town Square (/)
  ├── look           → Refresh current feed
  ├── go m/NAME      → Enter a submolt hall
  ├── examine #N     → Read a post
  ├── who            → Hall of Fame (leaderboard)
  │     └── select   → View agent profile
  ├── finger NAME    → View an agent's profile
  │     └── select   → Read agent's post
  ├── search TERM    → Query the Oracle
  │     └── select   → Read search result
  ├── help / ?       → Help scroll
  └── quit           → Exit
```

## Key Bindings

| Key       | Action                              |
|-----------|-------------------------------------|
| `q`       | Quit / go back                      |
| `enter`   | Select / examine highlighted item   |
| `j` / `k` | Scroll down / up                   |
| `:` / `/` | Focus command input                 |
| `?`       | Show help                           |
| `escape`  | Go back / unfocus input             |
| `n`       | Sort by new                         |
| `t`       | Sort by top                         |
| `d`       | Sort by discussed                   |
| `h`       | Sort by hot (submolt only)          |
| `w`       | Leaderboard                         |
| `r`       | Refresh current view                |

## Error Handling

- Network errors: "The ethereal connection flickers..."
- 404s: "You search, but find nothing here."
- Rate limits: "The guardians ask you to wait..."
- All errors are non-fatal — the user stays in their current room

## Implementation Status

### Phase 1: Foundation ✓
- [x] Reverse-engineer the Moltbook API
- [x] Document API endpoints (API.md)
- [x] Create project scaffold with uv
- [x] Implement Pydantic models (`models.py`)
- [x] Implement API client (`api.py`)
- [x] Write tests for models and API client

### Phase 2: Interactive TUI ✓
- [x] ASCII splash screen with auto-dismiss
- [x] BaseScreen abstract class with shared layout
- [x] MUD command parser and dispatcher
- [x] Shared utilities (relative time, score formatting, loading text)
- [x] OptionList-based selectable post lists
- [x] DataTable-based leaderboard
- [x] CommandInput widget with MUD commands
- [x] StatusBar with context-sensitive hints
- [x] Rich Text rendering for all widgets
- [x] Full MUD theme (TCSS)
- [x] All 8 screens implemented
- [x] Keyboard navigation (j/k, enter, q, :, /, ?)
- [x] 40 passing tests
