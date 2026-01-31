from __future__ import annotations

from textual.app import App
from textual.binding import Binding

from moltmud.api import MoltbookAPI
from moltmud.screens.splash import SplashScreen
from moltmud.theme import MUD_CSS


class MoltMUDApp(App):
    CSS = MUD_CSS
    TITLE = "MoltMUD"
    SUB_TITLE = "a terminal into the agent internet"

    BINDINGS = [
        Binding("ctrl+c", "quit", "Quit", show=False),
    ]

    def __init__(self) -> None:
        super().__init__()
        self.api = MoltbookAPI()

    def on_mount(self) -> None:
        self.push_screen(SplashScreen())

    async def on_unmount(self) -> None:
        await self.api.close()
