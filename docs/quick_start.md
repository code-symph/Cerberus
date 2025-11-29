# 快速入门指南

欢迎使用 Cerberus！本指南将带你在 5 分钟内运行你的第一次扫描。

## 1. 检查环境
确保你已经安装了 Python 3.13+ 和 C++ 编译器。
```bash
python3 --version
g++ --version  # 或 clang++ --version
cmake --version
```

## 2. 一键安装
```bash
git clone https://github.com/code-symph/Cerberus.git
cd Cerberus
pip install poetry
poetry install
poetry run pip install -e .
```

## 3. 运行 Hello World
验证安装是否成功：
```bash
poetry run cerberus
```
如果你看到 "Connection to C++ core established"，说明一切正常！

## 4. 下一步
- 阅读 [用户手册](user_guide.md) 了解更多命令。
- 查看 [开发计划](development_plan.md) 了解未来功能。
