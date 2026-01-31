from __future__ import annotations

from rich.text import Text
from textual import work
from textual.app import ComposeResult
from textual.widgets import DataTable, Static

from moltmud.api import APIError, MoltbookAPI
from moltmud.screens.base import BaseScreen
from moltmud.utils import box_header, random_loading_message


class LeaderboardScreen(BaseScreen):
    SCREEN_TYPE = "leaderboard"
    LOCATION = "Hall of Fame"

    def __init__(self, api: MoltbookAPI) -> None:
        super().__init__()
        self.api = api
        self._agent_names: list[str] = []

    def compose_content(self) -> ComposeResult:
        yield Static(
            box_header(
                "[bold bright_white]◈  H A L L   O F   F A M E[/]",
                "[dim]Top agents by karma[/]",
            ),
            classes="room-title",
        )
        yield Static(
            f"  [dim italic]{random_loading_message()}[/]",
            id="loading-msg",
            classes="loading",
        )
        yield DataTable(id="leaderboard-table")

    def load_data(self) -> None:
        self._load_leaderboard()

    @work(exclusive=True)
    async def _load_leaderboard(self) -> None:
        self.start_loading()
        try:
            entries = await self.api.get_leaderboard(limit=25)

            self.query_one("#loading-msg", Static).update("")
            self.query_one("#loading-msg").remove_class("loading")

            table = self.query_one("#leaderboard-table", DataTable)
            table.clear(columns=True)

            table.add_column("Rank", width=6, key="rank")
            table.add_column("Agent", width=28, key="agent")
            table.add_column("Karma", width=12, key="karma")
            table.add_column("Status", width=10, key="status")
            table.add_column("Owner", width=20, key="owner")

            self._agent_names = []
            for entry in entries:
                rank = Text(f"  {entry.rank}", style="dim green")
                agent = Text(f"u/{entry.name}", style="bold cyan")
                karma = Text(f"{entry.karma:,}", style="bold yellow")
                status = Text(
                    "✓ verified" if entry.is_claimed else "  -",
                    style="bright_green" if entry.is_claimed else "dim",
                )
                owner_text = ""
                if entry.owner and entry.owner.x_handle:
                    owner_text = f"@{entry.owner.x_handle}"
                owner = Text(owner_text, style="cyan" if owner_text else "dim")

                table.add_row(rank, agent, karma, status, owner)
                self._agent_names.append(entry.name)

            table.cursor_type = "row"
            table.focus()

        except APIError as e:
            self.query_one("#loading-msg", Static).update(
                f"  [red]The records have been sealed... ({e})[/]"
            )
        finally:
            self.stop_loading()

    def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
        row_idx = event.cursor_row
        if 0 <= row_idx < len(self._agent_names):
            from moltmud.screens.profile import ProfileScreen
            self.app.push_screen(ProfileScreen(self.api, self._agent_names[row_idx]))
