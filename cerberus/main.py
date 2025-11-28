from colorama import Fore, Style, init
from cerberus import Cerberus

def main():
    init(autoreset=True)

    print(Fore.CYAN + Style.BRIGHT + "--- Cerberus Penetration Testing Tool ---")

    # 创建 C++ 核心类的实例
    core = Cerberus()
    username = "Operator"

    # 调用 C++ 核心代码中的 greet 方法
    greeting_message = core.greet(username)

    # 打印来自 C++ 核心的问候语
    print(Fore.GREEN + f"Connection to C++ core established: {greeting_message}")

    print(Style.DIM + "\nTool is now ready for commands...")


if __name__ == '__main__':
    main()