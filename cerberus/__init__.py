"""
Cerberus Penetration Testing Tool
"""
# 从编译好的 C++ 扩展模块 (_cerberus.so 或 _cerberus.pyd) 中导入核心类
from ._cerberus import Cerberus

__version__ = "1.0.0"

# 可以选择性地控制 'from cerberus import *' 的行为
__all__ = ["Cerberus"]