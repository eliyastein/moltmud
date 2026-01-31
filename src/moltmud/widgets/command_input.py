from __future__ import annotations

from textual.suggester import SuggestFromList
from textual.widgets import Input

COMMANDS = [
    "go",
    "examine",
    "finger",
    "search",
    "who",
    "look",
    "back",
    "quit",
    "help",
    "sort",
]


class CommandInput(Input):
    """MUD command input bar with autocomplete."""

    DEFAULT_CSS = """
    CommandInput {
        dock: bottom;
        height: 3;
        min-height: 3;
        margin: 0;
        padding: 1 1 0 1;
        background: #102010;
        color: #00ff00;
        border-top: tall #00aa00;
    }
    CommandInput:focus {
        background: #0a300a;
        color: #33ff33;
        border-top: tall #00ff00;
    }
    CommandInput > .input--placeholder {
        color: #449944;
    }
    CommandInput > .input--suggestion {
        color: #335533;
    }
    CommandInput > .input--cursor {
        background: #00ff00;
        color: #000000;
    }
    """

    def __init__(self) -> None:
        super().__init__(
            placeholder="▸ enter command (type ? for help)",
            id="command-input",
            suggester=SuggestFromList(COMMANDS, case_sensitive=False),
        )
