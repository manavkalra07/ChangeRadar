from enum import Enum

from pydantic import BaseModel, Field


class ChangeType(str, Enum):
    added = "added"
    modified = "modified"
    removed = "removed"
    renamed = "renamed"


class AnalysisStatus(str, Enum):
    pending = "pending"
    running = "running"
    completed = "completed"
    failed = "failed"


class RepositorySummary(BaseModel):
    full_name: str
    default_branch: str
    description: str | None = None
    url: str


class PullRequestSummary(BaseModel):
    number: int
    title: str
    state: str
    author: str
    base_branch: str
    head_branch: str
    url: str
    body: str | None = None


class ChangedFile(BaseModel):
    path: str
    change_type: ChangeType
    additions: int = Field(default=0, ge=0)
    deletions: int = Field(default=0, ge=0)


class DependencyEdge(BaseModel):
    source: str
    target: str
    dependency_type: str


class Evidence(BaseModel):
    id: str
    source_type: str
    reference: str
    description: str


class ImpactItem(BaseModel):
    path: str
    kind: str
    evidence_ids: list[str]


class RiskResult(BaseModel):
    factors: list[str]
    missing: list[str]
    coverage: float = Field(ge=0, le=1)
