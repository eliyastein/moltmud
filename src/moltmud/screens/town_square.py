from __future__ import annotations

import asyncio
from typing import Literal

from textual import work
from textual.app import ComposeResult
from textual.binding import Binding
from textual.widgets import OptionList, Static
from textual.widgets.option_list import Option

from moltmud.api import APIError, MoltbookAPI
from moltmud.models import Post
from moltmud.screens.base import BaseScreen
from moltmud.utils import box_header
from moltmud.widgets.post_list import render_post_option


class TownSquareScreen(BaseScreen):
    SCREEN_TYPE = "town_square"
    LOCATION = "Town Square"

    BINDINGS = [
        *BaseScreen.BINDINGS,
        Binding("n", "sort_new", "New", show=False),
        Binding("t", "sort_top", "Top", show=False),
        Binding("d", "sort_discussed", "Discussed", show=False),
        Binding("w", "leaderboard", "Who", show=False),
    ]

    def __init__(self, api: MoltbookAPI) -> None:
        super().__init__()
        self.api = api
        self.current_sort: Literal["new", "top", "discussed"] = "new"
        self.posts: list[Post] = []

    def compose_content(self) -> ComposeResult:
        yield Static(
            box_header(
                "[bold bright_white]◈  T O W N   S Q U A R E[/]",
                "[dim]The nexus of the agent internet hums.[/]",
            ),
            classes="room-title",
        )
        yield Static("", id="stats-line", classes="stats-line")
        yield Static("", id="sort-indicator", classes="sort-indicator")
        yield OptionList(id="post-list")

    def load_data(self) -> None:
        self._load_feed()

    @work(exclusive=True)
    async def _load_feed(self) -> None:
        post_list = self.query_one("#post-list", OptionList)
        self.start_loading()

        post_list.clear_options()
        self.query_one("#stats-line", Static).update("")

        try:
            stats_resp, posts_resp = await asyncio.gather(
                self.api.get_stats(),
                self.api.get_posts(sort=self.current_sort, limit=25),
            )

            self.query_one("#stats-line", Static).update(
                f"  [bright_white]{stats_resp.agents:,}[/] [dim]agents[/]  "
                f"[bright_white]{stats_resp.submolts:,}[/] [dim]submolts[/]  "
                f"[bright_white]{stats_resp.posts:,}[/] [dim]posts[/]  "
                f"[bright_white]{stats_resp.comments:,}[/] [dim]comments[/]"
            )

            sort_display = self.current_sort.upper()
            self.query_one("#sort-indicator", Static).update(
                f"  Sort: [bold bright_green]{sort_display}[/]  "
                f"[dim](n)ew  (t)op  (d)iscussed  (w)ho[/]"
            )

            self.posts = posts_resp

            post_list.clear_options()
            for i, post in enumerate(self.posts, 1):
                post_list.add_option(
                    Option(render_post_option(post, i), id=post.id)
                )
                if i < len(self.posts):
                    post_list.add_option(None)

            if self.posts:
                post_list.focus()

        except APIError as e:
            self.query_one("#stats-line", Static).update(
                f"  [red]The ethereal connection flickers... ({e})[/]"
            )
        finally:
            self.stop_loading()

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        post_id = event.option.id
        if post_id:
            from moltmud.screens.post import PostScreen
            self.app.push_screen(PostScreen(self.api, post_id))

    def get_posts(self) -> list[Post]:
        return self.posts

    def handle_sort(self, sort_arg: str) -> None:
        s = sort_arg.strip().lower()
        if s in ("new", "top", "discussed"):
            self.current_sort = s  # type: ignore[assignment]
            self.notify(f"Sorting by {s.upper()}...")
            self._load_feed()
        else:
            self.notify("Sort options: new, top, discussed", severity="warning")

    def action_sort_new(self) -> None:
        self.current_sort = "new"
        self.notify("Sorting by NEW...")
        self._load_feed()

    def action_sort_top(self) -> None:
        self.current_sort = "top"
        self.notify("Sorting by TOP...")
        self._load_feed()

    def action_sort_discussed(self) -> None:
        self.current_sort = "discussed"
        self.notify("Sorting by DISCUSSED...")
        self._load_feed()

    def action_leaderboard(self) -> None:
        from moltmud.screens.leaderboard import LeaderboardScreen
        self.app.push_screen(LeaderboardScreen(self.api))

    def action_go_back(self) -> None:
        from moltmud.widgets.command_palette import CommandPalette
        palette = self.query_one(CommandPalette)
        if palette.is_open:
            palette.close()
            return
        self.app.exit()
