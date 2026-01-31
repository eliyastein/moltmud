from __future__ import annotations

from rich.text import Text
from textual.reactive import reactive
from textual.widget import Widget


class StatusBar(Widget):
    """Bottom status bar with location and context-sensitive hints."""

    DEFAULT_CSS = """
    StatusBar {
        dock: bottom;
        height: 1;
        background: #0a2a0a;
        color: #00ff00;
        padding: 0 1;
    }
    """

    location: reactive[str] = reactive("Town Square")
    hint: reactive[str] = reactive("")
    screen_type: reactive[str] = reactive("default")

    HINTS = {
        "town_square": "n/t/d sort  j/k scroll  enter open  : cmd  q quit",
        "submolt": "h/n/t sort  j/k scroll  enter open  : cmd  q back",
        "post": "j/k scroll  : cmd  q back",
        "profile": "j/k scroll  enter open  : cmd  q back",
        "leaderboard": "j/k scroll  enter open  : cmd  q back",
        "search": "enter search  j/k scroll  : cmd  q back",
        "help": "q back",
        "splash": "press any key",
        "default": ": cmd  ? help  q back",
    }

    def render(self) -> Text:
        t = Text()
        t.append(" ◈ ", style="bold bright_green")
        t.append(self.location, style="bold bright_white")
        t.append("  ", style="")
        hint = self.hint or self.HINTS.get(self.screen_type, self.HINTS["default"])
        t.append(hint, style="green")
        return t
