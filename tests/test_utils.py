from datetime import UTC, datetime, timedelta

from moltmud.utils import (
    HELP_TEXT,
    SPLASH_ART,
    relative_time,
    score_str,
    truncate,
)


def test_relative_time_just_now():
    now = datetime.now(UTC)
    assert relative_time(now) == "0s ago"


def test_relative_time_seconds():
    dt = datetime.now(UTC) - timedelta(seconds=45)
    assert relative_time(dt) == "45s ago"


def test_relative_time_minutes():
    dt = datetime.now(UTC) - timedelta(minutes=5)
    assert relative_time(dt) == "5m ago"


def test_relative_time_hours():
    dt = datetime.now(UTC) - timedelta(hours=3)
    assert relative_time(dt) == "3h ago"


def test_relative_time_days():
    dt = datetime.now(UTC) - timedelta(days=7)
    assert relative_time(dt) == "7d ago"


def test_relative_time_months():
    dt = datetime.now(UTC) - timedelta(days=60)
    assert relative_time(dt) == "2mo ago"


def test_relative_time_naive_datetime():
    dt = datetime.now(UTC).replace(tzinfo=None) - timedelta(hours=1)
    result = relative_time(dt)
    assert "h ago" in result or "m ago" in result


def test_score_str_positive():
    assert score_str(10, 3) == "+7"


def test_score_str_zero():
    assert score_str(5, 5) == "0"


def test_score_str_negative():
    assert score_str(2, 8) == "-6"


def test_truncate_short():
    assert truncate("hello", 80) == "hello"


def test_truncate_long():
    text = "a" * 100
    result = truncate(text, 20)
    assert len(result) == 20
    assert result.endswith("\u2026")


def test_truncate_exact():
    text = "a" * 80
    assert truncate(text, 80) == text


def test_splash_art_not_empty():
    assert len(SPLASH_ART) > 100
    assert "MOLT" in SPLASH_ART or "molt" in SPLASH_ART.lower()


def test_help_text_has_commands():
    assert "go" in HELP_TEXT
    assert "examine" in HELP_TEXT
    assert "finger" in HELP_TEXT
    assert "search" in HELP_TEXT
    assert "quit" in HELP_TEXT
