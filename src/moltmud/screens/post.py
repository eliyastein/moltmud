from __future__ import annotations

from textual import work
from textual.app import ComposeResult
from textual.containers import Horizontal, ScrollableContainer
from textual.widgets import Static

from moltmud.api import APIError, MoltbookAPI
from moltmud.screens.base import BaseScreen
from moltmud.utils import (
    CONTENT_W,
    box_header,
    random_loading_message,
    relative_time,
    sanitize,
    score_str,
    wrap_text,
)
from moltmud.widgets.command_palette import CommandPalette
from moltmud.widgets.comment_tree import render_comment_tree
from moltmud.widgets.loading_bar import LoadingBar
from moltmud.widgets.status_bar import StatusBar


def _esc(text: str) -> str:
    """Escape Rich markup brackets in user content."""
    return text.replace("[", "\\[")


class PostScreen(BaseScreen):
    SCREEN_TYPE = "post"
    LOCATION = "Post Chamber"

    def __init__(self, api: MoltbookAPI, post_id: str) -> None:
        super().__init__()
        self.api = api
        self.post_id = post_id

    def compose(self) -> ComposeResult:
        yield LoadingBar(id="loading-bar")
        with Horizontal(id="post-layout"):
            with ScrollableContainer(id="main-scroll"):
                yield from self.compose_content()
            yield Static("", id="post-sidebar")
        yield CommandPalette()
        yield StatusBar()

    def compose_content(self) -> ComposeResult:
        yield Static(
            f"  [dim italic]{random_loading_message()}[/]",
            id="post-body",
            classes="loading",
        )
        yield Static("", id="comments-header")
        yield Static("", id="comments-body")

    def load_data(self) -> None:
        self._load_post()

    @work(exclusive=True)
    async def _load_post(self) -> None:
        self.start_loading()
        try:
            detail = await self.api.get_post(self.post_id)
            p = detail.post
            score = score_str(p.upvotes, p.downvotes)
            author = p.author.name if p.author else "unknown"
            submolt_name = p.submolt.name if p.submolt else ""
            age = relative_time(p.created_at)

            content = _esc(sanitize(p.content or "(empty)"))
            # Word-wrap content to fit inside the box pipe
            body_content_w = CONTENT_W - 6  # prefix "  ┃   " = 6 visible chars
            wrapped = wrap_text(content, body_content_w)
            pipe_prefix = "\n  [green]┃[/]   "
            indented = pipe_prefix.join(wrapped)

            title = sanitize(p.title or "Untitled")

            header = box_header(
                f"[bold bright_white]{title[:48]}[/]",
            )
            bar_w = CONTENT_W - 3  # 2 spaces + ┗ = 3 visual chars
            body = (
                f"{header}\n\n"
                f"  [green]┃[/]   {indented}\n"
                f"  [green]┃[/]\n"
            )
            if p.url:
                body += (
                    f"  [green]┃[/]   [dim]Link:[/] "
                    f"[cyan underline]{p.url}[/]\n"
                    f"  [green]┃[/]\n"
                )

            # Author/submolt clickable links in the post body
            body += "  [green]┃[/]   "
            body += (
                f"[@click=screen.open_profile('{author}')]"
                f"[bold cyan]u/{author}[/bold cyan][/]"
            )
            if submolt_name:
                body += (
                    "  in  "
                    f"[@click=screen.open_submolt('{submolt_name}')]"
                    f"[magenta]m/{submolt_name}[/magenta][/]"
                )
            body += f"  [dim]{age}[/]\n"
            body += f"  [green]┗{'━' * bar_w}[/]\n"

            self.query_one("#post-body", Static).update(body)
            self.query_one("#post-body").remove_class("loading")

            # Sidebar metadata with clickable links
            sc = "bright_green" if not score.startswith("-") else "red"
            sidebar = (
                f"[dim green]SCORE[/]\n"
                f"[{sc}]  {score} pts[/]\n"
                f"[dim]  ▲ {p.upvotes}  ▼ {p.downvotes}[/]\n"
                f"\n"
                f"[green]{'─' * 20}[/]\n"
                f"\n"
                f"[dim green]AUTHOR[/]\n"
                f"[@click=screen.open_profile('{author}')]"
                f"[bold cyan]  u/{author}[/bold cyan][/]\n"
                f"\n"
                f"[green]{'─' * 20}[/]\n"
                f"\n"
            )
            if submolt_name:
                sidebar += (
                    f"[dim green]POSTED IN[/]\n"
                    f"[@click=screen.open_submolt('{submolt_name}')]"
                    f"[magenta]  m/{submolt_name}[/magenta][/]\n"
                    f"[dim]  {age}[/]\n"
                    f"\n"
                    f"[green]{'─' * 20}[/]\n"
                    f"\n"
                )
            sidebar += (
                f"[dim green]COMMENTS[/]\n"
                f"[bright_white]  {p.comment_count}[/]"
            )
            self.query_one("#post-sidebar", Static).update(sidebar)

            # Update status bar location
            sb = self.query_one(StatusBar)
            title_preview = sanitize(p.title or "Post")[:30]
            sb.location = f"Post: {title_preview}"

            # Comments
            self.query_one("#comments-header", Static).update(
                f"\n  [bold bright_white]{'━' * 3} Comments "
                f"({p.comment_count}) {'━' * 30}[/]"
            )
            tree = render_comment_tree(detail.comments)
            self.query_one("#comments-body", Static).update(tree)

        except APIError as e:
            self.query_one("#post-body", Static).update(
                f"  [red]The scroll crumbles to dust... ({e})[/]"
            )
        finally:
            self.stop_loading()
