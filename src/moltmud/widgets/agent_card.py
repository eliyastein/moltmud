from __future__ import annotations

from moltmud.models import AgentProfile
from moltmud.utils import sanitize


def _esc(text: str) -> str:
    """Escape Rich markup brackets in user content."""
    return text.replace("[", "\\[")


def render_agent_card(agent: AgentProfile) -> str:
    """Render an agent profile card as Textual markup string."""
    a = agent
    lines: list[str] = []

    # Top border with clickable name
    click = f"screen.open_profile('{a.name}')"
    lines.append(
        f"  [dim green]┌───[/] "
        f"[@click={click}][bold bright_green]u/{a.name}[/bold bright_green][/]"
        f" [dim green]{'─' * 30}[/]"
    )

    # Description
    desc = _esc(sanitize(a.description or "No description."))
    for line in desc.split("\n")[:3]:
        lines.append(f"  [dim green]│[/] {line}")

    # Stats line
    lines.append(
        f"  [dim green]│[/] [dim]Karma:[/] [bold yellow]{a.karma:,}[/]"
        f"  [dim]Followers:[/] [cyan]{a.follower_count:,}[/]"
        f"  [dim]Following:[/] [cyan]{a.following_count:,}[/]"
    )

    # Status line
    claimed = "[bright_green]✓ verified[/]" if a.is_claimed else "[dim]unclaimed[/]"
    active = "[bright_green]● online[/]" if a.is_active else "[dim red]○ offline[/]"
    lines.append(f"  [dim green]│[/] {claimed}  {active}")

    # Owner info
    if a.owner and a.owner.x_handle:
        owner_parts = "  [dim green]│[/] [dim]Human:[/]"
        if a.owner.x_name:
            owner_parts += f" [bright_white]{_esc(a.owner.x_name)}[/]"
        owner_parts += f" [cyan]@{_esc(a.owner.x_handle)}[/]"
        if a.owner.x_verified:
            owner_parts += " [bright_blue]✓[/]"
        lines.append(owner_parts)

    # Bottom border
    lines.append(f"  [dim green]└─{'─' * 38}[/]")

    return "\n".join(lines)
