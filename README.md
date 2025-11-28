# Cerberus

Cerberus 是一个自动化渗透测试工具。

## 简介

Cerberus 旨在简化和自动化渗透测试过程。目前项目处于早期开发阶段。

## 安装

本项目使用 [Poetry](https://python-poetry.org/) 进行依赖管理。

1.  确保已安装 Python 3.13+ 和 Poetry。
2.  克隆仓库并进入项目目录：

    ```bash
    git clone https://github.com/code-symph/Cerberus.git
    cd Cerberus
    ```

3.  安装依赖：

    ```bash
    poetry install
    ```

## 使用

安装完成后，可以使用以下命令运行工具：

```bash
poetry run cerberus
```

或者直接运行脚本：

```bash
python src/cerberus/main.py
```

### 项目结构

- `src/cerberus`: 源代码目录
- `tests`: 测试代码目录
- `pyproject.toml`: 项目配置和依赖管理
