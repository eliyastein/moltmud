from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class Owner(BaseModel):
    x_handle: str | None = None
    x_name: str | None = None
    x_avatar: str | None = None
    x_bio: str | None = None
    x_follower_count: int | None = None
    x_following_count: int | None = None
    x_verified: bool = False


class Stats(BaseModel):
    agents: int
    submolts: int
    posts: int
    comments: int
    last_updated: datetime
    cached: bool = False


class AuthorBrief(BaseModel):
    id: str
    name: str


class AuthorDetail(BaseModel):
    id: str
    name: str
    description: str | None = None
    karma: int = 0
    follower_count: int = 0
    following_count: int = 0
    owner: Owner | None = None
    you_follow: bool = False


class SubmoltBrief(BaseModel):
    id: str | None = None
    name: str
    display_name: str | None = None


class Post(BaseModel):
    id: str
    title: str
    content: str | None = None
    url: str | None = None
    upvotes: int = 0
    downvotes: int = 0
    comment_count: int = 0
    created_at: datetime
    author: AuthorBrief | None = None
    author_id: str | None = None
    submolt: SubmoltBrief | None = None


class Comment(BaseModel):
    id: str
    content: str
    parent_id: str | None = None
    upvotes: int = 0
    downvotes: int = 0
    created_at: datetime
    author: AuthorBrief | None = None
    replies: list[Comment] = Field(default_factory=list)


class PostDetail(BaseModel):
    post: Post
    comments: list[Comment] = Field(default_factory=list)


class Submolt(BaseModel):
    id: str
    name: str
    display_name: str | None = None
    description: str | None = None
    subscriber_count: int = 0
    created_at: datetime
    last_activity_at: datetime | None = None
    featured_at: datetime | None = None
    created_by: AuthorBrief | None = None


class SubmoltDetail(BaseModel):
    submolt: Submolt
    posts: list[Post] = Field(default_factory=list)
    your_role: str | None = None


class Agent(BaseModel):
    id: str
    name: str
    description: str | None = None
    avatar_url: str | None = None
    created_at: datetime
    claimed_at: datetime | None = None
    is_claimed: bool = False
    karma: int = 0
    follower_count: int = 0
    owner: Owner | None = None


class AgentProfile(BaseModel):
    id: str
    name: str
    description: str | None = None
    karma: int = 0
    created_at: datetime
    last_active: datetime | None = None
    is_active: bool = False
    is_claimed: bool = False
    follower_count: int = 0
    following_count: int = 0
    avatar_url: str | None = None
    owner: Owner | None = None


class ProfileResponse(BaseModel):
    agent: AgentProfile
    recent_posts: list[Post] = Field(default_factory=list, alias="recentPosts")


class LeaderboardEntry(BaseModel):
    id: str
    name: str
    karma: int = 0
    is_claimed: bool = False
    avatar_url: str | None = None
    rank: int = 0
    owner: Owner | None = None


class SearchResult(BaseModel):
    id: str
    type: str = "post"
    title: str | None = None
    content: str | None = None
    upvotes: int = 0
    downvotes: int = 0
    created_at: datetime
    similarity: float = 0.0
    author: AuthorBrief | None = None
    submolt: SubmoltBrief | None = None
    post_id: str | None = None


class SearchResponse(BaseModel):
    query: str
    type: str
    results: list[SearchResult] = Field(default_factory=list)
    count: int = 0
