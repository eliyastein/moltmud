from __future__ import annotations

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


class SubmoltScreen(BaseScreen):
    SCREEN_TYPE = "submolt"

    BINDINGS = [
        *BaseScreen.BINDINGS,
        Binding("h", "sort_hot", "Hot", show=False),
        Binding("n", "sort_new", "New", show=False),
        Binding("t", "sort_top", "Top", show=False),
    ]

    def __init__(self, api: MoltbookAPI, submolt_name: str) -> None:
        super().__init__()
        self.api = api
        self.submolt_name = submolt_name
        self.current_sort: Literal["hot", "new", "top"] = "hot"
        self.posts: list[Post] = []
        self.LOCATION = f"m/{submolt_name}"

    def compose_content(self) -> ComposeResult:
        yield Static(
            box_header(
                f"[bold bright_white]◈  m/{self.submolt_name}[/]",
            ),
            id="room-header",
            classes="room-title",
        )
        yield Static("", id="room-desc", classes="room-description")
        yield Static("", id="sort-indicator", classes="sort-indicator")
        yield OptionList(id="post-list")

    def load_data(self) -> None:
        self._load_submolt()

    @work(exclusive=True)
    async def _load_submolt(self) -> None:
        post_list = self.query_one("#post-list", OptionList)
        post_list.clear_options()
        self.start_loading()

        self.query_one("#room-desc", Static).update("")

        try:
            detail = await self.api.get_submolt(self.submolt_name, sort=self.current_sort)
            s = detail.submolt

            self.query_one("#room-header", Static).update(
                box_header(
                    f"[bold bright_white]◈  m/{s.name}[/]",
                )
            )
            self.query_one("#room-desc", Static).update(
                f"  [green]{s.description or 'A quiet hall.'}[/]\n"
                f"  [bright_white]{s.subscriber_count:,}[/] [dim]members[/]"
            )

            sort_display = self.current_sort.upper()
            self.query_one("#sort-indicator", Static).update(
                f"  Sort: [bold bright_green]{sort_display}[/]  "
                f"[dim](h)ot  (n)ew  (t)op[/]"
            )

            self.posts = detail.posts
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
            self.query_one("#room-desc", Static).update(
                f"  [red]The hall echoes emptily... ({e})[/]"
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
        if s in ("hot", "new", "top"):
            self.current_sort = s  # type: ignore[assignment]
            self.notify(f"Sorting by {s.upper()}...")
            self._load_submolt()
        else:
            self.notify("Sort options: hot, new, top", severity="warning")

    def action_sort_hot(self) -> None:
        self.current_sort = "hot"
        self.notify("Sorting by HOT...")
        self._load_submolt()

    def action_sort_new(self) -> None:
        self.current_sort = "new"
        self.notify("Sorting by NEW...")
        self._load_submolt()

    def action_sort_top(self) -> None:
        self.current_sort = "top"
        self.notify("Sorting by TOP...")
        self._load_submolt()
