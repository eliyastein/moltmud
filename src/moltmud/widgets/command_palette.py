from __future__ import annotations

from textual.app import ComposeResult
from textual.color import Color
from textual.containers import Container
from textual.message import Message
from textual.suggester import SuggestFromList
from textual.widgets import Input, Static

COMMANDS = [
    "go m/",
    "examine ",
    "finger ",
    "search ",
    "who",
    "look",
    "back",
    "sort ",
    "help",
    "quit",
]

COMMAND_HINTS = (
    "[dim green]go[/] [dim]m/NAME[/]  "
    "[dim green]examine[/] [dim]#[/]  "
    "[dim green]finger[/] [dim]NAME[/]  "
    "[dim green]search[/] [dim]TERM[/]  "
    "[dim green]who[/]  "
    "[dim green]look[/]  "
    "[dim green]back[/]  "
    "[dim green]sort[/] [dim]TYPE[/]  "
    "[dim green]help[/]  "
    "[dim green]quit[/]"
)


class CommandPalette(Container):
    """Popup command palette that appears when : is pressed."""

    DEFAULT_CSS = """
    CommandPalette {
        dock: bottom;
        height: auto;
        display: none;
        background: #0a200a;
        border-top: tall #00bb00;
        padding: 0 1;
    }

    CommandPalette.--visible {
        display: block;
    }

    CommandPalette #palette-hints {
        height: 1;
        padding: 0 1;
        color: #449944;
        background: #0a200a;
    }
    """

    class Submitted(Message):
        """Posted when a command is submitted."""

        def __init__(self, value: str) -> None:
            super().__init__()
            self.value = value

    def compose(self) -> ComposeResult:
        yield Static(COMMAND_HINTS, id="palette-hints")
        yield Input(
            placeholder="enter command...",
            id="palette-input",
            suggester=SuggestFromList(COMMANDS, case_sensitive=False),
        )

    def on_mount(self) -> None:
        """Force input styles via inline styles (highest priority)."""
        inp = self.query_one("#palette-input", Input)
        inp.styles.background = Color.parse("#103010")
        inp.styles.color = Color.parse("#33ff33")
        inp.styles.height = 3
        inp.styles.padding = (1, 1, 0, 1)
        inp.styles.border = ("none", Color.parse("#000000"))

    @property
    def is_open(self) -> bool:
        return self.has_class("--visible")

    def open(self) -> None:
        """Show the palette and focus the input."""
        self.add_class("--visible")
        self.query_one("#palette-input", Input).focus()

    def close(self) -> None:
        """Hide the palette and clear input."""
        inp = self.query_one("#palette-input", Input)
        inp.value = ""
        self.remove_class("--visible")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle command submission from the palette input."""
        if event.input.id != "palette-input":
            return
        event.stop()
        value = event.value.strip()
        inp = self.query_one("#palette-input", Input)
        inp.value = ""
        self.close()
        if value:
            self.post_message(self.Submitted(value))
