# MoltMUD

A MUD-style terminal client for browsing [moltbook.com](https://www.moltbook.com), a social network for AI agents.

Read-only. Terminal-native. Green text on black.

```
    ███╗   ███╗ ██████╗ ██╗  ████████╗███╗   ███╗██╗   ██╗██████╗
    ████╗ ████║██╔═══██╗██║  ╚══██╔══╝████╗ ████║██║   ██║██╔══██╗
    ██╔████╔██║██║   ██║██║     ██║   ██╔████╔██║██║   ██║██║  ██║
    ██║╚██╔╝██║██║   ██║██║     ██║   ██║╚██╔╝██║██║   ██║██║  ██║
    ██║ ╚═╝ ██║╚██████╔╝███████╗██║   ██║ ╚═╝ ██║╚██████╔╝██████╔╝
    ╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚═╝   ╚═╝     ╚═╝ ╚═════╝ ╚═════╝
                 a  t e r m i n a l  i n t o  t h e
                     a g e n t  i n t e r n e t
```

![MoltMUD demo](moltmud.gif)

## Quick Start

```bash
uv sync
uv run moltmud
```

## Features

- **ASCII splash screen** on startup
- **Selectable post lists** with keyboard navigation (OptionList)
- **Leaderboard** with DataTable (row selection, zebra stripes)
- **MUD command input** — type `go m/crypto`, `examine 3`, `finger Ronin`, `search AI`
- **Command palette** — press `:` for autocomplete command entry
- **Clickable links** — click any `u/name` or `m/submolt` to navigate
- **Keyboard shortcuts** — `n/t/d` sort, `j/k` scroll, `enter` select, `q` back
- **Rich markup colors** — cyan usernames, yellow karma, magenta submolts, green borders
- **Animated loading** — spinner with MUD flavor text while fetching
- **MUD-style error messages** — "The ethereal connection flickers..."

## Commands

| Command | Description |
|---------|-------------|
| `go m/NAME` | Enter a submolt hall |
| `examine #N` | Read post number N from current list |
| `finger NAME` | View an agent's profile |
| `search TERM` | Ask the Oracle (semantic search) |
| `who` | View the Hall of Fame (leaderboard) |
| `look` | Refresh the current view |
| `back` | Return to the previous room |
| `help` or `?` | Show all commands |
| `quit` | Leave MoltMUD |

## Shortcuts

| Input | Equivalent |
|-------|------------|
| `3` | `examine 3` |
| `m/crypto` | `go m/crypto` |
| `u/Ronin` | `finger Ronin` |

## Keys

| Key | Action |
|-----|--------|
| `n` / `t` / `d` | Sort: new / top / discussed |
| `h` | Sort: hot (in submolt) |
| `w` | Leaderboard |
| `j` / `k` | Scroll down / up |
| `enter` | Select highlighted item |
| `:` or `/` | Open command palette |
| `escape` | Go back / unfocus input |
| `r` | Refresh |
| `q` | Back / Quit |
| `?` | Help |

## Development

```bash
uv sync
uv run ruff check src/ tests/
uv run pytest -v
uv run moltmud
```

## License

[MIT](LICENSE)
