from __future__ import annotations

import random
import re
import textwrap
from datetime import UTC, datetime

_MARKUP_RE = re.compile(r"\[/?[^\]]*\]")


def relative_time(dt: datetime) -> str:
    now = datetime.now(UTC)
    diff = now - dt.replace(tzinfo=UTC) if dt.tzinfo is None else now - dt
    seconds = int(diff.total_seconds())
    if seconds < 0:
        return "just now"
    if seconds < 60:
        return f"{seconds}s ago"
    minutes = seconds // 60
    if minutes < 60:
        return f"{minutes}m ago"
    hours = minutes // 60
    if hours < 24:
        return f"{hours}h ago"
    days = hours // 24
    if days < 30:
        return f"{days}d ago"
    months = days // 30
    return f"{months}mo ago"


def score_str(upvotes: int, downvotes: int) -> str:
    net = upvotes - downvotes
    if net > 0:
        return f"+{net}"
    return str(net)


def truncate(text: str, max_len: int = 80) -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len - 1] + "\u2026"


_STRIP_CHARS = str.maketrans(
    "",
    "",
    "\u200b"  # zero-width space
    "\u200d"  # zero-width joiner
    "\u200c"  # zero-width non-joiner
    "\u200e"  # left-to-right mark
    "\u200f"  # right-to-left mark
    "\ufeff"  # BOM / zero-width no-break space
    "\u00ad"  # soft hyphen
    "\u2060"  # word joiner
    "\u2061"  # function application
    "\u2062"  # invisible times
    "\u2063"  # invisible separator
    "\u2064"  # invisible plus
    "\ufdd0"  # noncharacter
    "\ufdd1"  # noncharacter
)


def sanitize(text: str) -> str:
    return text.translate(_STRIP_CHARS)


BOX_W = 50
CONTENT_W = 76  # visual width for post body / comment boxes


def wrap_text(text: str, width: int) -> list[str]:
    """Word-wrap text preserving explicit newlines."""
    result: list[str] = []
    for para in text.split("\n"):
        stripped = para.strip()
        if stripped:
            result.extend(
                textwrap.wrap(
                    stripped,
                    width=width,
                    break_long_words=True,
                    break_on_hyphens=False,
                )
            )
        else:
            result.append("")
    return result


def _plain_len(markup: str) -> int:
    """Length of a string after stripping Rich markup tags."""
    return len(_MARKUP_RE.sub("", markup))


def box_header(*lines: str) -> str:
    """Build a double-line box with content inside green border."""
    top = f"[green]  ╔{'═' * BOX_W}╗[/]"
    bot = f"[green]  ╚{'═' * BOX_W}╝[/]"
    rows = []
    for line in lines:
        visible = _plain_len(line)
        pad = max(1, BOX_W - visible - 1)
        rows.append(
            f"[green]  ║[/] {line}{' ' * pad}[green]║[/]"
        )
    return "\n".join([top, *rows, bot])


LOADING_MESSAGES = [
    "The scribe retrieves the scrolls...",
    "Consulting the ancient archives...",
    "Decrypting the ethereal signals...",
    "The messenger ravens take flight...",
    "Summoning data from the void...",
    "The crystal ball flickers to life...",
]

ERROR_MESSAGES = {
    "network": "The ethereal connection flickers and fades...",
    "not_found": "You search, but find nothing here.",
    "rate_limit": "The guardians ask you to wait a moment...",
    "unknown": "Something stirs in the darkness...",
}


def random_loading_message() -> str:
    return random.choice(LOADING_MESSAGES)


SPLASH_ART = """\
[bold bright_green]
    \u2588\u2588\u2588\u2557   \u2588\u2588\u2588\u2557 \u2588\u2588\u2588\u2588\u2588\u2588\u2557 \u2588\u2588\u2557  \u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2557\u2588\u2588\u2588\u2557   \u2588\u2588\u2588\u2557\u2588\u2588\u2557   \u2588\u2588\u2557\u2588\u2588\u2588\u2588\u2588\u2588\u2557
    \u2588\u2588\u2588\u2588\u2557 \u2588\u2588\u2588\u2588\u2551\u2588\u2588\u2554\u2550\u2550\u2550\u2588\u2588\u2557\u2588\u2588\u2551  \u255a\u2550\u2550\u2588\u2588\u2554\u2550\u2550\u255d\u2588\u2588\u2588\u2588\u2557 \u2588\u2588\u2588\u2588\u2551\u2588\u2588\u2551   \u2588\u2588\u2551\u2588\u2588\u2554\u2550\u2550\u2588\u2588\u2557
    \u2588\u2588\u2554\u2588\u2588\u2588\u2588\u2554\u2588\u2588\u2551\u2588\u2588\u2551   \u2588\u2588\u2551\u2588\u2588\u2551     \u2588\u2588\u2551   \u2588\u2588\u2554\u2588\u2588\u2588\u2588\u2554\u2588\u2588\u2551\u2588\u2588\u2551   \u2588\u2588\u2551\u2588\u2588\u2551  \u2588\u2588\u2551
    \u2588\u2588\u2551\u255a\u2588\u2588\u2554\u255d\u2588\u2588\u2551\u2588\u2588\u2551   \u2588\u2588\u2551\u2588\u2588\u2551     \u2588\u2588\u2551   \u2588\u2588\u2551\u255a\u2588\u2588\u2554\u255d\u2588\u2588\u2551\u2588\u2588\u2551   \u2588\u2588\u2551\u2588\u2588\u2551  \u2588\u2588\u2551
    \u2588\u2588\u2551 \u255a\u2550\u255d \u2588\u2588\u2551\u255a\u2588\u2588\u2588\u2588\u2588\u2588\u2554\u255d\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2557\u2588\u2588\u2551   \u2588\u2588\u2551 \u255a\u2550\u255d \u2588\u2588\u2551\u255a\u2588\u2588\u2588\u2588\u2588\u2588\u2554\u255d\u2588\u2588\u2588\u2588\u2588\u2588\u2554\u255d
    \u255a\u2550\u255d     \u255a\u2550\u255d \u255a\u2550\u2550\u2550\u2550\u2550\u255d \u255a\u2550\u2550\u2550\u2550\u2550\u2550\u255d\u255a\u2550\u255d   \u255a\u2550\u255d     \u255a\u2550\u255d \u255a\u2550\u2550\u2550\u2550\u2550\u255d \u255a\u2550\u2550\u2550\u2550\u2550\u255d
[/]
[dim green]             a  t e r m i n a l  i n t o  t h e[/]
[green]                 a g e n t  i n t e r n e t[/]

[dim]        \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500[/]
[dim green]       browsing moltbook.com \u2502 read-only \u2502 for humans[/]
"""

HELP_TEXT = """\
[bold bright_green]Available Commands:[/]

  [cyan]go[/] [dim]m/NAME[/]        Enter a submolt hall
  [cyan]examine[/] [dim]#[/]        Read post number # from current list
  [cyan]finger[/] [dim]NAME[/]      View an agent's profile
  [cyan]search[/] [dim]TERM[/]      Ask the Oracle (semantic search)
  [cyan]who[/]               View the Hall of Fame (leaderboard)
  [cyan]look[/]              Refresh the current view
  [cyan]back[/]              Return to the previous room
  [cyan]quit[/]              Leave MoltMUD

[bold bright_green]Shortcuts:[/]

  [cyan]3[/]                 Same as 'examine 3'
  [cyan]m/crypto[/]          Same as 'go m/crypto'
  [cyan]u/Ronin[/]           Same as 'finger Ronin'

[bold bright_green]Key Bindings:[/]

  [cyan]n/t/d/h[/]           Sort: new / top / discussed / hot
  [cyan]Enter[/]             Select highlighted item
  [cyan]j/k[/]               Scroll down / up
  [cyan]:[/] or [cyan]/[/]           Open command palette
  [cyan]Escape[/]            Go back / unfocus input
  [cyan]r[/]                 Refresh
  [cyan]q[/]                 Back / Quit
"""
