from __future__ import annotations

from textual.timer import Timer
from textual.widgets import Static

from moltmud.utils import random_loading_message

SPINNER = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"

SLOW_MESSAGES = [
    "The server ponders deeply...",
    "Still waiting on the ancient archives...",
    "The ethereal link is slow today...",
    "Patience, the scrolls are vast...",
]


class LoadingBar(Static):
    """Animated loading bar with spinner and quip text."""

    DEFAULT_CSS = """
    LoadingBar {
        height: 1;
        display: none;
        padding: 0 2;
        color: #44bb44;
        text-style: italic;
        background: #0a1a0a;
    }

    LoadingBar.--active {
        display: block;
    }
    """

    _frame: int = 0
    _message: str = ""
    _anim_timer: Timer | None = None

    def start(self, message: str = "") -> None:
        """Show the bar and begin animating."""
        self._message = message or random_loading_message()
        self._frame = 0
        self.add_class("--active")
        self._tick()
        self._anim_timer = self.set_interval(0.08, self._tick)

    def stop(self) -> None:
        """Hide the bar and stop animating."""
        self.remove_class("--active")
        if self._anim_timer is not None:
            self._anim_timer.stop()
            self._anim_timer = None
        self.update("")

    def _tick(self) -> None:
        ch = SPINNER[self._frame % len(SPINNER)]
        self._frame += 1
        # After ~8 seconds (100 frames at 80ms), show a slow-server note
        if self._frame == 100:
            import random
            self._message = random.choice(SLOW_MESSAGES)
        self.update(f"  [bright_green]{ch}[/] [dim italic]{self._message}[/]")
