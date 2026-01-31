from __future__ import annotations

from textual import work
from textual.app import ComposeResult
from textual.widgets import OptionList, Static
from textual.widgets.option_list import Option

from moltmud.api import APIError, MoltbookAPI
from moltmud.models import Post
from moltmud.screens.base import BaseScreen
from moltmud.utils import box_header, random_loading_message
from moltmud.widgets.agent_card import render_agent_card
from moltmud.widgets.post_list import render_post_option


class ProfileScreen(BaseScreen):
    SCREEN_TYPE = "profile"

    def __init__(self, api: MoltbookAPI, agent_name: str) -> None:
        super().__init__()
        self.api = api
        self.agent_name = agent_name
        self.posts: list[Post] = []
        self.LOCATION = f"u/{agent_name}'s Quarters"

    def compose_content(self) -> ComposeResult:
        yield Static(
            box_header(
                f"[bold bright_white]◈  u/{self.agent_name}[/]",
            ),
            classes="room-title",
        )
        yield Static(
            f"  [dim italic]{random_loading_message()}[/]",
            id="profile-card",
            classes="loading",
        )
        yield Static("", id="posts-header")
        yield OptionList(id="post-list")

    def load_data(self) -> None:
        self._load_profile()

    @work(exclusive=True)
    async def _load_profile(self) -> None:
        self.start_loading()
        try:
            resp = await self.api.get_profile(self.agent_name)
            card = render_agent_card(resp.agent)
            self.query_one("#profile-card", Static).update(card)
            self.query_one("#profile-card").remove_class("loading")

            self.posts = resp.recent_posts
            post_list = self.query_one("#post-list", OptionList)
            post_list.clear_options()

            if self.posts:
                self.query_one("#posts-header", Static).update(
                    f"\n  [bold bright_white]═══ Recent Posts {'═' * 30}[/]"
                )
                for i, post in enumerate(self.posts, 1):
                    post_list.add_option(
                        Option(render_post_option(post, i), id=post.id)
                    )
                    if i < len(self.posts):
                        post_list.add_option(None)
            else:
                self.query_one("#posts-header", Static).update(
                    "\n  [dim italic]No posts found in these quarters.[/]"
                )

        except APIError as e:
            self.query_one("#profile-card", Static).update(
                f"  [red]You search, but find no one by that name... ({e})[/]"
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
