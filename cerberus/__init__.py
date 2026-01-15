"""
Cerberus Penetration Testing Tool
"""
from ._cerberus import Cerberus, PortResult

__version__ = "1.0.0"

class BasePlugin:
    """
    所有 Cerberus 插件的基类。
    用户自定义插件必须继承此类并实现 run 方法。
    """
    def __init__(self):
        pass

    @property
    def name(self) -> str:
        """插件名称，默认使用类名"""
        return self.__class__.__name__

    @property
    def description(self) -> str:
        """插件描述"""
        return "No description provided."
    
    @property
    def version(self) -> str:
        """插件版本"""
        return "1.0"

    def run(self, target: str, scan_results: list, context: dict) -> None:
        """
        执行插件逻辑。

        Args:
            target (str): 目标 IP 地址。
            scan_results (list[PortResult]): C++ 扫描返回的完整结果列表（包含 port, banner 等）。
            context (dict): 全局上下文信息（配置、参数、超时设置等）。
        """
        raise NotImplementedError("Plugin must implement run method")

__all__ = ["Cerberus", "BasePlugin", "PortResult"]