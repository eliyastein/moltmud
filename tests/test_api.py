import pytest
import pytest_asyncio

from moltmud.api import MoltbookAPI


@pytest_asyncio.fixture
async def api():
    client = MoltbookAPI()
    yield client
    await client.close()


@pytest.mark.asyncio
async def test_get_stats(api: MoltbookAPI):
    stats = await api.get_stats()
    assert stats.agents > 0
    assert stats.posts > 0


@pytest.mark.asyncio
async def test_get_posts(api: MoltbookAPI):
    posts = await api.get_posts(sort="new", limit=3)
    assert len(posts) > 0
    assert posts[0].title


@pytest.mark.asyncio
async def test_get_leaderboard(api: MoltbookAPI):
    entries = await api.get_leaderboard(limit=3)
    assert len(entries) > 0
    assert entries[0].rank == 1
    assert entries[0].karma > 0
