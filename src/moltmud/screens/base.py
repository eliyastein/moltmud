from __future__ import annotations

from typing import TYPE_CHECKING

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import ScrollableContainer
from textual.screen import Screen
from textual.widgets import Static

from moltmud.commands import dispatch_command, parse_command
from moltmud.widgets.command_palette import CommandPalette
from moltmud.widgets.loading_bar import LoadingBar
from moltmud.widgets.status_bar import StatusBar

if TYPE_CHECKING:
    from moltmud.models import Post


class BaseScreen(Screen):
    """Abstract base screen with shared layout."""

    BINDINGS = [
        Binding("colon", "focus_command", "Command", show=False),
        Binding("slash", "focus_command", "Command", show=False),
        Binding("question_mark", "show_help", "Help", show=False),
        Binding("escape", "escape", "Back", show=False),
        Binding("q", "go_back", "Back", show=False),
        Binding("r", "refresh", "Refresh", show=False),
        Binding("j", "scroll_down", "Scroll Down", show=False),
        Binding("k", "scroll_up", "Scroll Up", show=False),
    ]

    SCREEN_TYPE = "default"
    LOCATION = "Unknown"

    def compose(self) -> ComposeResult:
        yield LoadingBar(id="loading-bar")
        with ScrollableContainer(id="main-scroll"):
            yield from self.compose_content()
        yield CommandPalette()
        yield StatusBar()

    def compose_content(self) -> ComposeResult:
        """Override in subclasses to provide screen-specific content."""
        yield Static("Loading...")

    def on_mount(self) -> None:
        sb = self.query_one(StatusBar)
        sb.location = self.LOCATION
        sb.screen_type = self.SCREEN_TYPE
        self.load_data()

    def load_data(self) -> None:
        """Override in subclasses to load data from API."""

    def get_posts(self) -> list[Post]:
        """Override in subclasses that have a post list for examine commands."""
        return []

    def start_loading(self, message: str = "") -> None:
        """Show animated loading bar."""
        self.query_one("#loading-bar", LoadingBar).start(message)

    def stop_loading(self) -> None:
        """Hide animated loading bar."""
        self.query_one("#loading-bar", LoadingBar).stop()

    def on_command_palette_submitted(self, event: CommandPalette.Submitted) -> None:
        """Handle command submission from the palette."""
        raw = event.value
        cmd = parse_command(raw)
        if cmd is None:
            return

        if cmd.verb == "look":
            self.notify("Refreshing...")
            self.load_data()
            return
        if cmd.verb == "sort":
            self.handle_sort(cmd.argument)
            return

        context = {"posts": self.get_posts()}
        dispatch_command(self.app, cmd, context)

    def handle_sort(self, sort_arg: str) -> None:
        """Override in subclasses that support sorting."""
        self.notify("Sorting is not available here.", severity="warning")

    def action_focus_command(self) -> None:
        palette = self.query_one(CommandPalette)
        if palette.is_open:
            palette.close()
        else:
            palette.open()

    def action_show_help(self) -> None:
        from moltmud.screens.help import HelpScreen
        self.app.push_screen(HelpScreen())

    def action_escape(self) -> None:
        palette = self.query_one(CommandPalette)
        if palette.is_open:
            palette.close()
            self.set_focus(None)
        elif len(self.app.screen_stack) > 1:
            self.app.pop_screen()

    def action_go_back(self) -> None:
        palette = self.query_one(CommandPalette)
        if palette.is_open:
            palette.close()
            return
        if len(self.app.screen_stack) > 1:
            self.app.pop_screen()
        else:
            self.app.exit()

    def action_refresh(self) -> None:
        palette = self.query_one(CommandPalette)
        if palette.is_open:
            return
        self.notify("Refreshing...")
        self.load_data()

    def action_scroll_down(self) -> None:
        self.query_one("#main-scroll").scroll_down(animate=False)

    def action_scroll_up(self) -> None:
        self.query_one("#main-scroll").scroll_up(animate=False)

    def action_open_profile(self, name: str) -> None:
        """Navigate to a user's profile. Used by [@click] action links."""
        from moltmud.screens.profile import ProfileScreen
        api = self.app.api  # type: ignore[attr-defined]
        self.app.push_screen(ProfileScreen(api, name))

    def action_open_submolt(self, name: str) -> None:
        """Navigate to a submolt. Used by [@click] action links."""
        from moltmud.screens.submolt import SubmoltScreen
        api = self.app.api  # type: ignore[attr-defined]
        self.app.push_screen(SubmoltScreen(api, name))
