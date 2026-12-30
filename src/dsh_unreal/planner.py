"""Deterministic, read-only task planning helpers."""

from __future__ import annotations

from typing import Any


def build_plan(task: str) -> dict[str, Any]:
    description = " ".join(task.split())
    if not description:
        raise ValueError("Task description must not be empty.")

    lowered = description.casefold()
    phases = [
        {
            "name": "环境与项目检查",
            "actions": [
                "识别 Unreal Engine 版本、目标项目和平台",
                "检查项目结构、插件依赖与版本兼容性",
            ],
        },
        {
            "name": "实施方案",
            "actions": [
                "拆分资源、关卡、蓝图/C++ 与自动化任务",
                "列出预期文件变更、风险和回滚点",
            ],
        },
        {
            "name": "执行与验证",
            "actions": [
                "在用户授权范围内执行最小变更",
                "运行适用的构建或自动化测试并保存日志",
            ],
        },
        {
            "name": "交付",
            "actions": [
                "汇总变更、测试证据、已知限制和回滚方法",
            ],
        },
    ]
    if any(word in lowered for word in ("level", "关卡", "场景", "地图")):
        phases[1]["actions"].append("明确目标关卡、Actor 清单、坐标系和命名规则")
    if any(word in lowered for word in ("blueprint", "蓝图", "c++", "cpp")):
        phases[1]["actions"].append("明确 Blueprint/C++ 边界、模块依赖和编译目标")
    if any(word in lowered for word in ("package", "打包", "发布")):
        phases[1]["actions"].append("确认目标平台、构建配置、签名与分发要求")

    return {
        "task": description,
        "mode": "read-only-plan",
        "execution_authorized": False,
        "phases": phases,
        "acceptance": [
            "目标项目和引擎版本明确",
            "所有变更均在授权项目范围内",
            "执行结果有日志、退出码或可检查产物",
            "未实机验证的部分明确标注",
        ],
    }
