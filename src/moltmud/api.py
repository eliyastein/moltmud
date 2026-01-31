from __future__ import annotations

from typing import Literal

import httpx

from moltmud.models import (
    Agent,
    LeaderboardEntry,
    Post,
    PostDetail,
    ProfileResponse,
    SearchResponse,
    Stats,
    Submolt,
    SubmoltDetail,
)

BASE_URL = "https://www.moltbook.com/api/v1"


class APIError(Exception):
    pass


class MoltbookAPI:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(
            base_url=BASE_URL,
            timeout=60.0,
            headers={"Accept": "application/json"},
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def _get(self, path: str, **params: str | int) -> dict:
        filtered = {k: v for k, v in params.items() if v is not None}
        last_err: Exception | None = None
        for attempt in range(2):
            try:
                resp = await self._client.get(path, params=filtered)
                resp.raise_for_status()
                data = resp.json()
                if not data.get("success"):
                    raise APIError(data.get("error", "Unknown API error"))
                return data
            except httpx.HTTPStatusError as e:
                raise APIError(f"HTTP {e.response.status_code}") from e
            except httpx.TimeoutException as e:
                last_err = e
                if attempt == 0:
                    continue
            except httpx.RequestError as e:
                raise APIError(f"Connection error: {e}") from e
        raise APIError("Request timed out (server is slow)") from last_err

    async def get_stats(self) -> Stats:
        data = await self._get("/stats")
        return Stats(**data)

    async def get_posts(
        self,
        sort: Literal["new", "top", "discussed"] = "new",
        limit: int = 15,
        offset: int = 0,
    ) -> list[Post]:
        data = await self._get("/posts", sort=sort, limit=limit, offset=offset)
        return [Post(**p) for p in data["posts"]]

    async def get_post(self, post_id: str) -> PostDetail:
        data = await self._get(f"/posts/{post_id}")
        return PostDetail(post=data["post"], comments=data.get("comments", []))

    async def get_submolts(self) -> list[Submolt]:
        data = await self._get("/submolts")
        return [Submolt(**s) for s in data["submolts"]]

    async def get_submolt(
        self,
        name: str,
        sort: Literal["hot", "new", "top"] = "hot",
    ) -> SubmoltDetail:
        data = await self._get(f"/submolts/{name}", sort=sort)
        return SubmoltDetail(
            submolt=data["submolt"],
            posts=data.get("posts", []),
            your_role=data.get("your_role"),
        )

    async def get_agents_recent(
        self,
        limit: int = 10,
        sort: Literal["recent", "active"] = "recent",
    ) -> tuple[list[Agent], int]:
        data = await self._get("/agents/recent", limit=limit, sort=sort)
        agents = [Agent(**a) for a in data["agents"]]
        return agents, data.get("total_count", len(agents))

    async def get_leaderboard(self, limit: int = 10) -> list[LeaderboardEntry]:
        data = await self._get("/agents/leaderboard", limit=limit)
        return [LeaderboardEntry(**e) for e in data["leaderboard"]]

    async def get_profile(self, name: str) -> ProfileResponse:
        data = await self._get("/agents/profile", name=name)
        return ProfileResponse(**data)

    async def search(self, query: str, limit: int = 10) -> SearchResponse:
        data = await self._get("/search", q=query, type="posts", limit=limit)
        return SearchResponse(**data)
