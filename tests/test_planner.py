import pytest

from dsh_unreal.planner import build_plan


def test_plan_is_read_only_and_mentions_level_details():
    result = build_plan("Create a greybox test level")

    assert result["mode"] == "read-only-plan"
    assert result["execution_authorized"] is False
    assert any("目标关卡" in action for action in result["phases"][1]["actions"])


def test_plan_rejects_empty_task():
    with pytest.raises(ValueError):
        build_plan("   ")
