# 常见问题 (FAQ)

## 安装问题

### Q: 编译 C++ 扩展失败，提示找不到 Python.h？
**A:** 请确保安装了 Python 开发包。
- Ubuntu: `sudo apt install python3-dev`
- Fedora: `sudo dnf install python3-devel`

### Q: 提示 `CMake is not installed`？
**A:** Cerberus 依赖 CMake 构建 C++ 部分。请安装 CMake 3.20 或更高版本。

## 使用问题

### Q: 运行扫描需要 root 权限吗？
**A:** 如果使用 SYN 扫描 (半连接扫描) 等底层网络功能，通常需要 root/管理员权限。普通的 TCP 连接扫描不需要。

### Q: 如何编写自己的插件？
**A:** 请参考 [Python API 文档](api/python_api.md) 中的插件开发部分。

### Q: 支持 Windows 吗？
**A:** 目前主要支持 Linux 和 macOS。Windows 支持正在开发中，可能需要手动配置编译器环境 (Visual Studio)。
