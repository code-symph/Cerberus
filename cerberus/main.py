import argparse
import sys
import os
import signal
from colorama import Fore, Style, init
from cerberus import Cerberus

from cerberus.core.plugin_manager import load_plugins
from cerberus.utils.helpers import parse_ports, get_service_name

def signal_handler(sig, frame):
    print(f"\n{Fore.RED}[!] 用户中断。正在退出...{Style.RESET_ALL}")
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

def main():
    init(autoreset=True)
    
    parser = argparse.ArgumentParser(description="Cerberus 渗透测试工具")
    parser.add_argument("-t", "--target", required=True, help="目标 IP 地址")
    parser.add_argument("-p", "--ports", default="1-1024", help="要扫描的端口 (例如 80,443 或 1-1000)")
    parser.add_argument("--threads", type=int, default=100, help="并发线程数 (默认: 100)")
    parser.add_argument("--timeout", type=int, default=1500, help="Socket 超时时间 ms (默认: 1500)")
    parser.add_argument("--plugin-dir", default="plugins", help="包含插件的目录")
    
    args = parser.parse_args()

    print(Fore.CYAN + Style.BRIGHT + r"""
   ______          __                         
  / ____/___  ____/ /_  ___  _______  _______
 / /   / _ \/ ___/ __ \/ _ \/ ___/ / / / ___/
/ /___/  __/ /  / /_/ /  __/ /  / /_/ (__  ) 
\____/\___/_/  /_.___/\___/_/   \__,_/____/  
                                             
    """ + Style.RESET_ALL)
    print(f"{Fore.BLUE}[*] 目标主机: {Style.BRIGHT}{args.target}")
    
    try:
        core = Cerberus()
    except Exception as e:
        print(Fore.RED + f"[FATAL] C++ 核心初始化失败: {e}")
        sys.exit(1)
    target_ports = parse_ports(args.ports)
    print(f"{Fore.BLUE}[*] 端口范围 : {len(target_ports)} 个端口待扫描")
    print(f"{Fore.BLUE}[*] 线程数   : {args.threads}")
    print(f"{Fore.BLUE}[*] 超时时间 : {args.timeout}ms")
    print(f"\n{Fore.YELLOW}[+] 开始扫描与 Banner 抓取...")
    
    try:
        scan_results = core.scan_target(args.target, target_ports, args.threads, args.timeout)
    except AttributeError:
        print(Fore.RED + Style.BRIGHT + "\n[FATAL] 错误: C++ 扩展方法签名不匹配。")
        print(Fore.YELLOW + "[*] 请重新编译: poetry run pip install -e . --no-build-isolation --force-reinstall\n")
        sys.exit(1)

    if not scan_results:
        print(Fore.RED + "[-] 未发现开放端口。")
    else:
        print(Fore.GREEN + f"[+] 发现 {len(scan_results)} 个开放端口:\n")
        
        print(f"{'端口':<10} {'状态':<10} {'服务':<15} {'BANNER'}")
        print(f"{'-'*4}       {'-'*5}      {'-'*7}        {'-'*20}")
        
        for res in scan_results:
            service = get_service_name(res.port)
            banner_display = res.banner if res.banner else ""
            
            if banner_display:
                banner_str = f"{Fore.LIGHTBLACK_EX}{banner_display}{Style.RESET_ALL}"
            else:
                banner_str = ""

            port_str = f"{res.port}/tcp"
            print(f"{Fore.GREEN}{port_str:<10}{Style.RESET_ALL} {'open':<10} {service:<15} {banner_str}")

    current_dir = os.getcwd()
    plugin_path = os.path.join(current_dir, args.plugin_dir)
    
    if not os.path.exists(plugin_path):
        try:
            os.makedirs(plugin_path)
        except OSError:
            pass

    loaded_plugins = load_plugins(plugin_path)
    
    if loaded_plugins and scan_results:
        print(f"\n{Fore.MAGENTA}[*] 正使用 {len(loaded_plugins)} 个插件分析结果...")
        context = {
            "timeout": args.timeout, 
            "args": vars(args),
            "target_ip": args.target
        }
        
        for plugin in loaded_plugins:
            try:
                plugin.run(args.target, scan_results, context)
            except NotImplementedError:
                print(Fore.YELLOW + f"[!] 插件 {plugin.name} 未实现 run() 方法。")
            except Exception as e:
                print(Fore.RED + f"[!] 插件 {plugin.name} 崩溃: {e}")
                
    elif loaded_plugins and not scan_results:
         print(f"\n{Fore.MAGENTA}[*] 跳过插件 (无开放端口)。")
    elif not loaded_plugins:
        pass 
        
    print(Style.DIM + "\n[+] 扫描完成。")

if __name__ == '__main__':
    main()