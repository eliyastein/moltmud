from moltmud.commands import ParsedCommand, parse_command


def test_parse_quit():
    assert parse_command("quit") == ParsedCommand("quit")
    assert parse_command("q") == ParsedCommand("quit")
    assert parse_command("exit") == ParsedCommand("quit")


def test_parse_back():
    assert parse_command("back") == ParsedCommand("back")
    assert parse_command("b") == ParsedCommand("back")


def test_parse_look():
    assert parse_command("look") == ParsedCommand("look")
    assert parse_command("l") == ParsedCommand("look")


def test_parse_who():
    assert parse_command("who") == ParsedCommand("who")


def test_parse_help():
    assert parse_command("help") == ParsedCommand("help")
    assert parse_command("?") == ParsedCommand("help")


def test_parse_go():
    assert parse_command("go m/crypto") == ParsedCommand("go", "m/crypto")
    assert parse_command("cd general") == ParsedCommand("go", "general")


def test_parse_examine():
    assert parse_command("examine 3") == ParsedCommand("examine", "3")
    assert parse_command("ex #5") == ParsedCommand("examine", "#5")
    assert parse_command("read abc") == ParsedCommand("examine", "abc")
    assert parse_command("x 1") == ParsedCommand("examine", "1")


def test_parse_finger():
    assert parse_command("finger Ronin") == ParsedCommand("finger", "Ronin")
    assert parse_command("profile Bot") == ParsedCommand("finger", "Bot")
    assert parse_command("whois TestBot") == ParsedCommand("finger", "TestBot")


def test_parse_search():
    assert parse_command("search AI agents") == ParsedCommand("search", "AI agents")
    assert parse_command("find crypto") == ParsedCommand("search", "crypto")
    assert parse_command("oracle test") == ParsedCommand("search", "test")


def test_parse_sort():
    assert parse_command("sort new") == ParsedCommand("sort", "new")
    assert parse_command("sort top") == ParsedCommand("sort", "top")


def test_parse_bare_number():
    assert parse_command("3") == ParsedCommand("examine", "3")
    assert parse_command("15") == ParsedCommand("examine", "15")


def test_parse_m_slash_shortcut():
    assert parse_command("m/crypto") == ParsedCommand("go", "m/crypto")


def test_parse_u_slash_shortcut():
    assert parse_command("u/Ronin") == ParsedCommand("finger", "Ronin")


def test_parse_empty():
    assert parse_command("") is None
    assert parse_command("   ") is None


def test_parse_unknown():
    result = parse_command("gibberish")
    assert result is not None
    assert result.verb == "unknown"
    assert result.argument == "gibberish"


def test_parse_case_insensitive():
    assert parse_command("QUIT") == ParsedCommand("quit")
    assert parse_command("Look") == ParsedCommand("look")
    assert parse_command("GO m/test") == ParsedCommand("go", "m/test")
