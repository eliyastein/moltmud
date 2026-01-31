from __future__ import annotations

from textual.app import ComposeResult
from textual.binding import Binding
from textual.events import Key
from textual.screen import Screen
from textual.widgets import Static

from moltmud.utils import SPLASH_ART
from moltmud.widgets.status_bar import StatusBar


class SplashScreen(Screen):
    """ASCII art splash screen, dismisses on any key or after 3 seconds."""

    DEFAULT_CSS = """
    SplashScreen {
        align: center middle;
        background: #0a0a0a;
    }
    #splash-art {
        content-align: center middle;
        width: 100%;
        height: auto;
        padding: 2 0;
    }
    """

    BINDINGS = [
        Binding("any", "dismiss_splash", show=False),
    ]

    def compose(self) -> ComposeResult:
        yield Static(SPLASH_ART, id="splash-art")
        sb = StatusBar()
        sb.location = "Entrance"
        sb.screen_type = "splash"
        yield sb

    def on_mount(self) -> None:
        self.set_timer(1.5, self._auto_dismiss)

    def on_key(self, event: Key) -> None:
        event.prevent_default()
        self._enter()

    def _auto_dismiss(self) -> None:
        if self.is_current:
            self._enter()

    def _enter(self) -> None:
        from moltmud.screens.town_square import TownSquareScreen
        api = self.app.api  # type: ignore[attr-defined]
        self.app.switch_screen(TownSquareScreen(api))
