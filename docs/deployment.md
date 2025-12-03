# Cerberus 部署指南

本文档详细介绍 Cerberus 的各种部署方式及其适用场景。

## 📋 目录

- [快速选择](#快速选择)
- [方式 1: 容器化部署](#方式-1-容器化部署)
- [方式 2: 独立二进制](#方式-2-独立二进制)
- [方式 3: 开发环境](#方式-3-开发环境)
- [故障排除](#故障排除)

## 🎯 快速选择

| 使用场景 | 推荐方式 | 优势 |
|---------|---------|------|
| **普通用户** | 方式 2: 独立二进制 | ✅ 无需任何依赖<br>✅ 一个文件搞定 |
| **云部署/CI/CD** | 方式 1: 容器化 | ✅ 环境隔离<br>✅ 易于管理 |
| **开发贡献者** | 方式 3: 开发环境 | ✅ 代码调试<br>✅ 热重载 |

---

## 🚢 方式 1: 容器化部署

使用 Podman（推荐）或 Docker 运行 Cerberus。

### 前提条件

安装 Podman 或 Docker：

**推荐：Podman**（无守护进程，更安全）
```bash
# Arch Linux
sudo pacman -S podman

# Ubuntu/Debian
sudo apt install podman

# macOS
brew install podman
```

**或者：Docker**
```bash
# Ubuntu/Debian
sudo apt install docker.io

# macOS
brew install --cask docker
```

### 构建与运行

```bash
# 1. 克隆仓库
git clone https://github.com/code-symph/Cerberus.git
cd Cerberus

# 2. 构建容器镜像（自动检测 Podman/Docker）
./scripts/build-container.sh

# 3. 运行容器
podman run --rm -it cerberus:latest

# 或使用 Docker
docker run --rm -it cerberus:latest
```

### 高级用法

**挂载本地目录**（用于扫描结果输出）：
```bash
podman run --rm -it -v ./output:/output cerberus:latest
```

**自定义镜像标签**：
```bash
./scripts/build-container.sh v1.0.0
podman run --rm -it cerberus:v1.0.0
```

**进入容器 Shell**：
```bash
podman run --rm -it --entrypoint /bin/bash cerberus:latest
```

---

## 📦 方式 2: 独立二进制

构建一个独立的可执行文件，无需 Python 环境即可运行。

### 前提条件

仅在**首次构建时**需要：
- Python 3.13+
- CMake 3.20+
- C++ 编译器（GCC/Clang）

### 构建步骤

```bash
# 1. 克隆仓库
git clone https://github.com/code-symph/Cerberus.git
cd Cerberus

# 2. 运行自动化构建脚本
./scripts/build-binary.sh
```

构建完成后，可执行文件位于 `dist/cerberus`。

### 分发与使用

```bash
# 复制到系统路径（可选）
sudo cp dist/cerberus /usr/local/bin/

# 直接运行
./dist/cerberus

# 或从任何位置
cerberus
```

**注意**: 
- ✅ 二进制文件可以复制到任何机器运行，无需 Python
- ⚠️ 仅支持相同操作系统和架构（Linux x86_64 二进制不能在 macOS 运行）

---

## 🛠️ 方式 3: 开发环境

适合项目贡献者和需要调试的开发者。

### 前提条件

- Python 3.13+
- CMake 3.20+
- C++ 编译器（GCC/Clang，支持 C++17）
- Poetry（Python 包管理器）

### 安装系统依赖

**Arch Linux:**
```bash
sudo pacman -S python cmake gcc
```

**Ubuntu/Debian:**
```bash
sudo apt install python3 python3-pip cmake g++
```

**macOS:**
```bash
brew install python cmake
```

### 安装 Poetry

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### 构建项目

```bash
# 1. 克隆仓库
git clone https://github.com/code-symph/Cerberus.git
cd Cerberus

# 2. 安装构建依赖
poetry run pip install scikit-build-core pybind11

# 3. 以开发模式安装（会自动编译 C++ 扩展）
poetry run pip install -e . --no-build-isolation
```

### 运行

```bash
poetry run cerberus
```

### 开发工作流

**重新编译 C++ 模块**：
```bash
poetry run pip install -e . --no-build-isolation --force-reinstall
```

**运行测试**：
```bash
poetry run pytest
```

---

## 🔧 故障排除

### 容器构建失败

**问题**: "permission denied" 错误
```bash
# 解决方案：将用户添加到 Docker/Podman 组
sudo usermod -aG docker $USER
# 或
sudo usermod -aG podman $USER
# 重新登录或运行：
newgrp docker
```

### 二进制构建失败

**问题**: "C++ compiler not found"
```bash
# 安装编译器
sudo apt install g++  # Ubuntu/Debian
sudo pacman -S gcc    # Arch Linux
```

**问题**: PyInstaller 打包后运行出错
```bash
# 清理并重新构建
rm -rf build/ dist/
./scripts/build-binary.sh
```

### Python 开发环境问题

**问题**: "ModuleNotFoundError: No module named 'cerberus'"
```bash
# 确保在 poetry 环境中运行
poetry run cerberus
```

**问题**: C++ 扩展未编译
```bash
# 强制重新编译
poetry run pip install -e . --no-build-isolation --force-reinstall
```

---

## 📞 获取帮助

如果遇到其他问题：

1. 查看 [FAQ 文档](faq.md)
2. 提交 [GitHub Issue](https://github.com/code-symph/Cerberus/issues)
3. 阅读 [贡献指南](../CONTRIBUTING.md)
