import os
import importlib.util
import inspect
from typing import List
from colorama import Fore
from cerberus import BasePlugin

def load_plugins(plugin_dir: str) -> List[BasePlugin]:
    """动态加载指定目录下的插件"""
    plugins = []
    if not os.path.exists(plugin_dir):
        return plugins

    for filename in os.listdir(plugin_dir):
        if filename.endswith(".py") and not filename.startswith("__"):
            path = os.path.join(plugin_dir, filename)
            spec = importlib.util.spec_from_file_location(filename[:-3], path)
            if spec and spec.loader:
                try:
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    
                    for name, obj in inspect.getmembers(module):
                        if (inspect.isclass(obj) and 
                            issubclass(obj, BasePlugin) and 
                            obj is not BasePlugin):
                            plugins.append(obj())
                except Exception as e:
                    print(Fore.RED + f"[!] 加载插件失败 {filename}: {e}")
    return plugins
