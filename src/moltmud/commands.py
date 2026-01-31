from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from textual.app import App


@dataclass
class ParsedCommand:
    verb: str
    argument: str = ""


def parse_command(raw: str) -> ParsedCommand | None:
    text = raw.strip()
    if not text:
        return None

    lower = text.lower()

    shortcuts = {
        "q": ParsedCommand("quit"),
        "quit": ParsedCommand("quit"),
        "exit": ParsedCommand("quit"),
        "b": ParsedCommand("back"),
        "back": ParsedCommand("back"),
        "look": ParsedCommand("look"),
        "l": ParsedCommand("look"),
        "who": ParsedCommand("who"),
        "help": ParsedCommand("help"),
        "?": ParsedCommand("help"),
    }
    if lower in shortcuts:
        return shortcuts[lower]

    parts = text.split(maxsplit=1)
    verb = parts[0].lower()
    arg = parts[1] if len(parts) > 1 else ""

    if verb in ("go", "cd"):
        return ParsedCommand("go", arg)
    if verb in ("examine", "ex", "read", "x"):
        return ParsedCommand("examine", arg)
    if verb in ("finger", "profile", "whois"):
        return ParsedCommand("finger", arg)
    if verb in ("search", "find", "oracle"):
        return ParsedCommand("search", arg)
    if verb == "sort":
        return ParsedCommand("sort", arg)

    # Bare number -> examine #N
    if lower.isdigit():
        return ParsedCommand("examine", lower)

    # m/NAME -> go
    if lower.startswith("m/"):
        return ParsedCommand("go", text)

    # u/NAME -> finger
    if lower.startswith("u/"):
        return ParsedCommand("finger", text[2:])

    return ParsedCommand("unknown", text)


def dispatch_command(app: App, cmd: ParsedCommand, context: dict) -> None:
    from moltmud.screens.leaderboard import LeaderboardScreen
    from moltmud.screens.post import PostScreen
    from moltmud.screens.profile import ProfileScreen
    from moltmud.screens.search import SearchScreen
    from moltmud.screens.submolt import SubmoltScreen

    api = app.api  # type: ignore[attr-defined]

    if cmd.verb == "quit":
        app.exit()
    elif cmd.verb == "back":
        if len(app.screen_stack) > 1:
            app.pop_screen()
        else:
            app.notify("You are already at the entrance.", severity="warning")
    elif cmd.verb == "go":
        name = cmd.argument.removeprefix("m/").strip()
        if name:
            app.notify(f"Entering m/{name}...")
            app.push_screen(SubmoltScreen(api, name))
        else:
            app.notify("Go where? Usage: go m/NAME", severity="warning")
    elif cmd.verb == "examine":
        posts = context.get("posts", [])
        arg = cmd.argument.strip().lstrip("#")
        if arg.isdigit():
            idx = int(arg) - 1
            if 0 <= idx < len(posts):
                app.push_screen(PostScreen(api, posts[idx].id))
            else:
                app.notify(
                    f"No scroll #{arg}. Try 1-{len(posts)}.",
                    severity="warning",
                )
        elif arg:
            app.push_screen(PostScreen(api, arg))
        else:
            app.notify("Examine what? Usage: examine #", severity="warning")
    elif cmd.verb == "finger":
        name = cmd.argument.removeprefix("u/").strip()
        if name:
            app.notify(f"Looking up u/{name}...")
            app.push_screen(ProfileScreen(api, name))
        else:
            app.notify("Finger whom? Usage: finger NAME", severity="warning")
    elif cmd.verb == "who":
        app.push_screen(LeaderboardScreen(api))
    elif cmd.verb == "search":
        app.push_screen(SearchScreen(api, query=cmd.argument if cmd.argument else None))
    elif cmd.verb == "help":
        from moltmud.screens.help import HelpScreen
        app.push_screen(HelpScreen())
    elif cmd.verb == "unknown":
        app.notify(f"Huh? '{cmd.argument}' — type ? for help", severity="warning")
