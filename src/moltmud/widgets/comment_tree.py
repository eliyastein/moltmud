from __future__ import annotations

from moltmud.models import Comment
from moltmud.utils import CONTENT_W, relative_time, sanitize, score_str, wrap_text


def _esc(text: str) -> str:
    """Escape Rich markup brackets in user content."""
    return text.replace("[", "\\[")


def render_comment(comment: Comment, depth: int = 0) -> str:
    """Render a single comment with its replies as Textual markup string."""
    pipe = "  [green]┃[/] " if depth == 0 else "  [dim green]│[/] " * depth + "  "

    # Calculate how many visible characters the pipe prefix + indent occupy
    # depth 0: "  ┃ " + "  " = 6;  depth d>0: (4*d + 2) + 2 = 4d+4
    prefix_w = 6 if depth == 0 else 4 * depth + 4
    content_w = max(CONTENT_W - prefix_w, 30)

    author = comment.author.name if comment.author else "unknown"
    age = relative_time(comment.created_at)
    score = score_str(comment.upvotes, comment.downvotes)
    raw_content = _esc(sanitize(comment.content))
    sc = "yellow" if not score.startswith("-") else "red"

    # Word-wrap the content to fit inside the box
    wrapped = wrap_text(raw_content, content_w)
    content = f"\n{pipe}  ".join(wrapped)

    lines: list[str] = []

    # Header line with box-drawing connector
    if depth == 0:
        lines.append(
            f"  [green]┏━[/] "
            f"[@click=screen.open_profile('{author}')][bold cyan]u/{author}[/bold cyan][/]"
            f"  [dim {sc}]{score}[/]"
            f"  [dim]{age}[/]"
        )
    else:
        prefix = "  [dim green]│[/] " * depth
        lines.append(
            f"{prefix}"
            f"  [dim green]╭─[/] "
            f"[@click=screen.open_profile('{author}')][bold cyan]u/{author}[/bold cyan][/]"
            f"  [dim {sc}]{score}[/]"
            f"  [dim]{age}[/]"
        )

    # Content
    lines.append(f"{pipe}  {content}")

    # Replies
    for reply in comment.replies:
        lines.append(render_comment(reply, depth + 1))

    # Close top-level comment
    if depth == 0:
        bar_w = CONTENT_W - 3  # 2 spaces + ┗ = 3 visual chars
        lines.append(f"  [dim green]┗{'━' * bar_w}[/]")

    return "\n".join(lines)


def render_comment_tree(comments: list[Comment]) -> str:
    """Render a full comment tree as Textual markup string."""
    if not comments:
        return "    [dim italic]The chamber is silent. No comments yet.[/]"

    parts: list[str] = []
    for comment in comments:
        parts.append(render_comment(comment))
    return "\n".join(parts)
