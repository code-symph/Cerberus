# Cerberus

Cerberus 是一个自动化渗透测试工具，采用 Python + C++ 混合架构进行开发。

## 简介

Cerberus 旨在简化和自动化渗透测试过程。项目使用 Python 作为主要接口，并通过 pybind11 集成 C++ 核心模块以实现高性能。目前项目处于早期开发阶段。

## 依赖要求

- Python 3.13+
- CMake 3.20+
- C++ 编译器（支持 C++11 或更高版本）
- pybind11
- Poetry（用于依赖管理）

## 安装

### 1. 克隆仓库

```bash
git clone https://github.com/code-symph/Cerberus.git
cd Cerberus
```

### 2. 安装构建依赖

确保系统中已安装 CMake 和 C++ 编译器。

**Arch Linux:**
```bash
sudo pacman -S cmake gcc
```

**Ubuntu/Debian:**
```bash
sudo apt install cmake g++
```

**macOS:**
```bash
brew install cmake
```

### 3. 安装 Python 依赖并构建项目

本项目使用 Poetry 进行依赖管理，并使用 scikit-build-core 自动构建 C++ 扩展模块。

首先安装构建依赖：
```bash
poetry run pip install scikit-build-core pybind11
```

然后以开发模式安装项目（会自动编译 C++ 扩展）：
```bash
poetry run pip install -e . --no-build-isolation
```

## 使用

安装完成后，可以使用以下命令运行工具：

```bash
poetry run cerberus
```

成功运行后，你应该看到类似以下的输出：
```
--- Cerberus Penetration Testing Tool ---
Connection to C++ core established: Hello, Operator from C++!

Tool is now ready for commands...
```

## 开发

### 项目结构

```
Cerberus/
├── cerberus/           # Python 包目录
│   ├── __init__.py     # 包初始化（导入 C++ 扩展）
│   └── main.py         # 主入口点
├── cpp/                # C++ 源代码
│   ├── include/        # C++ 头文件
│   ├── src/            # C++ 源文件
│   │   ├── cerberus.cpp    # 核心 C++ 实现
│   │   └── bindings.cpp    # pybind11 绑定
│   └── CMakeLists.txt      # C++ 构建配置
├── tests/              # 测试代码目录
├── CMakeLists.txt      # 主 CMake 配置文件
└── pyproject.toml      # 项目配置和依赖管理
```

### 重新编译 C++ 扩展

如果修改了 C++ 代码，需要重新安装以触发重新编译：

```bash
poetry run pip install -e . --no-build-isolation --force-reinstall --no-deps
```

## 技术栈

- **Python 3.13**: 主要开发语言
- **C++**: 高性能核心模块
- **pybind11**: Python/C++ 绑定库
- **CMake**: C++ 构建系统
- **scikit-build-core**: Python 包构建后端
- **Poetry**: Python 依赖管理

## 许可证

本项目采用 GPL-3.0 许可证。详见 [LICENSE](LICENSE) 文件。

