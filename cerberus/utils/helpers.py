from typing import List
from colorama import Fore

def parse_ports(port_str: str) -> List[int]:
    """解析端口字符串，支持 '80', '80,443', '1-100'"""
    ports = set()
    parts = port_str.split(',')
    for part in parts:
        part = part.strip()
        if '-' in part:
            try:
                start, end = map(int, part.split('-'))
                if start > end: start, end = end, start
                if end - start > 65535:
                     print(Fore.RED + f"[!] 端口范围过大: {part}")
                     continue
                ports.update(range(start, end + 1))
            except ValueError:
                print(Fore.RED + f"[!] 无效的端口范围格式: {part}")
        elif part:
            try:
                p = int(part)
                if 0 < p <= 65535:
                    ports.add(p)
                else:
                    print(Fore.RED + f"[!] 无效的端口号: {p}")
            except ValueError:
                print(Fore.RED + f"[!] 无效的端口号: {part}")
    return sorted(list(ports))

def get_service_name(port: int) -> str:
    common_ports = {
        21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
        80: "HTTP", 443: "HTTPS", 445: "SMB", 3306: "MySQL",
        5432: "PostgreSQL", 6379: "Redis", 8080: "HTTP-Proxy",
        27017: "MongoDB"
    }
    return common_ports.get(port, "未知")
