"""Command-line interface for DSH Unreal Engine Skill."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .bridge import initialize_bridge
from .diagnostics import doctor, inspect_project
from .planner import build_plan


def _emit(data: dict[str, Any], as_json: bool) -> None:
    if as_json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return
    for key, value in data.items():
        print(f"{key}: {value}")


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dsh-unreal",
        description="大肥鱼 Unreal Engine 专业开发技能包",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    doctor_parser = subparsers.add_parser("doctor", help="只读检测本机 Unreal 环境")
    doctor_parser.add_argument("--json", action="store_true", dest="as_json")

    inspect_parser = subparsers.add_parser("inspect", help="只读检查 .uproject 项目")
    inspect_parser.add_argument("project", type=Path)
    inspect_parser.add_argument("--json", action="store_true", dest="as_json")

    plan_parser = subparsers.add_parser("plan", help="生成只读任务计划")
    plan_parser.add_argument("--task", required=True)

    bridge_parser = subparsers.add_parser(
        "bridge-init", help="在指定项目中生成 Unreal Editor Python 桥接脚手架"
    )
    bridge_parser.add_argument("project", type=Path)
    bridge_parser.add_argument("--json", action="store_true", dest="as_json")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = make_parser().parse_args(argv)
    try:
        if args.command == "doctor":
            _emit(doctor(), args.as_json)
            return 0
        if args.command == "inspect":
            result = inspect_project(args.project)
            _emit(result, args.as_json)
            return 0 if result["valid"] else 2
        if args.command == "plan":
            _emit(build_plan(args.task), True)
            return 0
        if args.command == "bridge-init":
            result = initialize_bridge(args.project)
            _emit(result, args.as_json)
            return 0
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
