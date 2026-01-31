from __future__ import annotations

from rich.text import Text

from moltmud.models import Post, SearchResult
from moltmud.utils import relative_time, sanitize, score_str, truncate

# Max visible width for option content (excluding OptionList padding)
OPT_W = 72


def _pad_line(t: Text, width: int = OPT_W) -> None:
    """Pad or truncate a Text line to a fixed width."""
    plain = t.plain
    last_nl = plain.rfind("\n")
    line_len = len(plain) - last_nl - 1 if last_nl >= 0 else len(plain)
    if line_len < width:
        t.append(" " * (width - line_len))
    elif line_len > width:
        t.truncate(len(plain) - (line_len - width))


def render_post_option(post: Post, index: int) -> Text:
    """Render a post as a Rich Text object for use in OptionList."""
    score = score_str(post.upvotes, post.downvotes)
    submolt = f"m/{post.submolt.name}" if post.submolt else ""
    author = post.author.name if post.author else "unknown"
    age = relative_time(post.created_at)
    title = truncate(sanitize(post.title or "(untitled)"), OPT_W - 8)
    comments = post.comment_count

    t = Text()

    # Line 1: index, score, submolt, age
    score_color = "bright_green" if not score.startswith("-") else "red"
    t.append(f" {index:>2} ", style="dim green")
    t.append(f"{score:>5} ", style=f"bold {score_color}")
    t.append(f"{submolt:<16} ", style="magenta")
    t.append(f"{age:>7} ", style="dim")
    t.append(f" {comments} cmt{'s' if comments != 1 else ''}", style="dim")
    t.append("\n")

    # Line 2: title
    t.append(f"     {title}", style="bold bright_white")
    t.append("\n")

    # Line 3: author
    t.append("     ", style="")
    t.append(f"u/{author}", style="cyan")

    return t


def render_search_option(result: SearchResult, index: int) -> Text:
    """Render a search result as a Rich Text object for OptionList."""
    score = score_str(result.upvotes, result.downvotes)
    submolt = f"m/{result.submolt.name}" if result.submolt else ""
    author = result.author.name if result.author else "unknown"
    title = truncate(sanitize(result.title or "(untitled)"), OPT_W - 8)
    sim = f"{result.similarity:.0%}"

    t = Text()

    # Line 1: index, score, submolt, similarity
    score_color = "bright_green" if not score.startswith("-") else "red"
    t.append(f" {index:>2} ", style="dim green")
    t.append(f"{score:>5} ", style=f"bold {score_color}")
    t.append(f"{submolt:<16} ", style="magenta")
    t.append(f"match: {sim}", style="yellow")
    t.append("\n")

    # Line 2: title
    t.append(f"     {title}", style="bold bright_white")
    t.append("\n")

    # Line 3: author
    t.append("     ", style="")
    t.append(f"u/{author}", style="cyan")

    return t
