from __future__ import annotations

from textual import work
from textual.app import ComposeResult
from textual.binding import Binding
from textual.widgets import Input, OptionList, Static
from textual.widgets.option_list import Option

from moltmud.api import APIError, MoltbookAPI
from moltmud.models import SearchResult
from moltmud.screens.base import BaseScreen
from moltmud.utils import box_header
from moltmud.widgets.post_list import render_search_option


class SearchScreen(BaseScreen):
    SCREEN_TYPE = "search"
    LOCATION = "The Oracle"

    BINDINGS = [
        *BaseScreen.BINDINGS,
        Binding("slash", "focus_search", "Search", show=False),
    ]

    def __init__(self, api: MoltbookAPI, query: str | None = None) -> None:
        super().__init__()
        self.api = api
        self.initial_query = query
        self._results: list[SearchResult] = []

    def compose_content(self) -> ComposeResult:
        yield Static(
            box_header(
                "[bold bright_white]◈  T H E   O R A C L E[/]",
                "[dim]Speak your query and the Oracle shall answer.[/]",
            ),
            classes="room-title",
        )
        yield Input(
            placeholder="Enter your query...",
            id="search-input",
        )
        yield Static("", id="search-status")
        yield OptionList(id="result-list")

    def on_mount(self) -> None:
        super().on_mount()
        self.query_one("#search-input", Input).focus()
        if self.initial_query:
            self.query_one("#search-input", Input).value = self.initial_query
            self._run_search(self.initial_query)

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "search-input":
            query = event.value.strip()
            if query:
                self._run_search(query)
            else:
                self.notify("Enter a search query.", severity="warning")
            return

    @work(exclusive=True)
    async def _run_search(self, query: str) -> None:
        status = self.query_one("#search-status", Static)
        result_list = self.query_one("#result-list", OptionList)

        status.update("  [dim italic]The Oracle ponders...[/]")
        result_list.clear_options()
        self.start_loading()

        try:
            resp = await self.api.search(query, limit=15)
            self._results = resp.results

            if not resp.results:
                status.update(
                    "  [dim italic]The Oracle finds nothing matching your query.[/]"
                )
                return

            status.update(
                f"  [dim]The Oracle reveals[/] "
                f"[bright_white]{resp.count}[/] [dim]result(s):[/]"
            )

            for i, result in enumerate(resp.results, 1):
                rid = result.post_id or result.id
                result_list.add_option(
                    Option(render_search_option(result, i), id=rid)
                )
                if i < len(resp.results):
                    result_list.add_option(None)

            result_list.focus()

        except APIError as e:
            status.update(f"  [red]The Oracle is troubled... ({e})[/]")
        finally:
            self.stop_loading()

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        post_id = event.option.id
        if post_id:
            from moltmud.screens.post import PostScreen
            self.app.push_screen(PostScreen(self.api, post_id))

    def action_focus_search(self) -> None:
        self.query_one("#search-input", Input).focus()
