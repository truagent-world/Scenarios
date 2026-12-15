"""Closed completion gate when the package is opened without its experiment controller."""
from maslab.world_sdk import WorldHandler, guard, query


class ThreeSystemsPackage(WorldHandler):
    @query(summary="查询本场景所需的运行入口")
    def runtime_information(self) -> dict:
        return {"launcher": "experiments/openlib_probe/three_systems/run_trial.py"}

    @guard(summary="三系统完成门禁由实验运行器核验，通用启动器保留关闭状态")
    def merge_complete(self) -> bool:
        return False
