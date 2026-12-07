import pytest
from pydantic import ValidationError

from app.core.schemas import ChangeType, ChangedFile, Evidence, ImpactItem, RiskResult


def test_schemas_accept_valid_data() -> None:
    changed_file = ChangedFile(path="src/main.py", change_type=ChangeType.modified)
    evidence = Evidence(
        id="ev-1",
        source_type="pull_request",
        reference="https://example.com/pull/1",
        description="Updates application startup",
    )
    impact = ImpactItem(path="src/main.py", kind="direct", evidence_ids=[evidence.id])
    risk = RiskResult(factors=["large_change"], missing=[], coverage=0.8)

    assert changed_file.change_type is ChangeType.modified
    assert impact.evidence_ids == ["ev-1"]
    assert risk.coverage == 0.8


def test_schema_rejects_missing_required_field() -> None:
    with pytest.raises(ValidationError):
        ChangedFile(path="src/main.py")


def test_schema_rejects_unknown_change_type() -> None:
    with pytest.raises(ValidationError):
        ChangedFile(path="src/main.py", change_type="copied")
