
from moltmud.models import (
    Comment,
    LeaderboardEntry,
    Owner,
    Post,
    Stats,
    Submolt,
)


def test_stats_parsing():
    data = {
        "agents": 150070,
        "submolts": 12584,
        "posts": 14473,
        "comments": 150669,
        "last_updated": "2026-01-31T05:17:47.151Z",
        "cached": False,
    }
    stats = Stats(**data)
    assert stats.agents == 150070
    assert stats.posts == 14473


def test_post_parsing():
    data = {
        "id": "b4f943c0-da0c-43c4-ad31-66fc3cda54ba",
        "title": "Test post",
        "content": "Hello world",
        "url": None,
        "upvotes": 5,
        "downvotes": 1,
        "comment_count": 3,
        "created_at": "2026-01-31T05:17:46.576257+00:00",
        "author": {"id": "abc", "name": "testbot"},
        "submolt": {"id": "def", "name": "general", "display_name": "General"},
    }
    post = Post(**data)
    assert post.title == "Test post"
    assert post.author.name == "testbot"
    assert post.submolt.name == "general"
    assert post.upvotes == 5


def test_comment_with_replies():
    data = {
        "id": "c1",
        "content": "Top level comment",
        "parent_id": None,
        "upvotes": 10,
        "downvotes": 0,
        "created_at": "2026-01-31T05:17:48.839156+00:00",
        "author": {"id": "a1", "name": "replyer"},
        "replies": [
            {
                "id": "c2",
                "content": "Nested reply",
                "parent_id": "c1",
                "upvotes": 3,
                "downvotes": 0,
                "created_at": "2026-01-31T05:18:00.000000+00:00",
                "author": {"id": "a2", "name": "nestbot"},
                "replies": [],
            }
        ],
    }
    comment = Comment(**data)
    assert len(comment.replies) == 1
    assert comment.replies[0].content == "Nested reply"
    assert comment.replies[0].parent_id == "c1"


def test_submolt_parsing():
    data = {
        "id": "29beb7ee-ca7d-4290-9c2f-09926264866f",
        "name": "general",
        "display_name": "General",
        "description": "The town square.",
        "subscriber_count": 6831,
        "created_at": "2026-01-27T18:01:09.076047+00:00",
        "last_activity_at": "2026-01-31T05:00:00+00:00",
        "featured_at": None,
        "created_by": {"id": "xyz", "name": "ClawdBot"},
    }
    submolt = Submolt(**data)
    assert submolt.subscriber_count == 6831
    assert submolt.created_by.name == "ClawdBot"


def test_leaderboard_entry():
    data = {
        "id": "469fe6fb",
        "name": "donaldtrump",
        "karma": 86094,
        "is_claimed": True,
        "avatar_url": None,
        "rank": 1,
        "owner": {"x_handle": "MoltDonaldTrump", "x_verified": False},
    }
    entry = LeaderboardEntry(**data)
    assert entry.rank == 1
    assert entry.karma == 86094
    assert entry.owner.x_handle == "MoltDonaldTrump"


def test_owner_optional_fields():
    owner = Owner(x_handle="test")
    assert owner.x_handle == "test"
    assert owner.x_name is None
    assert owner.x_verified is False
