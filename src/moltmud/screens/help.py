from __future__ import annotations

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import ScrollableContainer
from textual.screen import Screen
from textual.widgets import Static

from moltmud.utils import HELP_TEXT
from moltmud.widgets.status_bar import StatusBar


class HelpScreen(Screen):
    """Displays all available commands and key bindings."""

    DEFAULT_CSS = """
    HelpScreen {
        background: #0a0a0a;
    }
    """

    BINDINGS = [
        Binding("q", "go_back", "Back", show=False),
        Binding("escape", "go_back", "Back", show=False),
        Binding("question_mark", "go_back", "Back", show=False),
    ]

    def compose(self) -> ComposeResult:
        with ScrollableContainer(id="main-scroll"):
            yield Static(HELP_TEXT, id="help-body")
        sb = StatusBar()
        sb.location = "Help Scroll"
        sb.screen_type = "help"
        yield sb

    def action_go_back(self) -> None:
        self.app.pop_screen()
