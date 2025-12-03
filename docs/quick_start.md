# Cerberus 快速开始指南

欢迎使用 Cerberus！本指南将帮助你在 **5 分钟内**上手 Cerberus。

## 🎯 选择你的方式

根据你的需求，选择最适合的部署方式：

| 你是... | 推荐方式 | 时间 |
|--------|---------|------|
| 普通用户，想快速试用 | [方式 2: 独立二进制](#方式-2-独立二进制-推荐新手) | ⏱ 3 分钟 |
| 熟悉容器技术 | [方式 1: 容器化部署](#方式-1-容器化部署) | ⏱ 2 分钟 |
| 开发者，想贡献代码 | [详细部署文档](deployment.md#方式-3-开发环境) | ⏱ 10 分钟 |

---

## 方式 1: 容器化部署

**前提条件**: 安装 Podman 或 Docker

```bash
# 克隆仓库
git clone https://github.com/code-symph/Cerberus.git
cd Cerberus

# 构建并运行（一条命令）
./scripts/build-container.sh && podman run --rm -it cerberus:latest
```

✅ **完成！** Cerberus 现在正在容器中运行。

---

## 方式 2: 独立二进制（推荐新手）

**前提条件**: 仅在首次构建时需要 Python 3.13+、CMake、C++ 编译器

```bash
# 克隆仓库
git clone https://github.com/code-symph/Cerberus.git
cd Cerberus

# 一键构建
./scripts/build-binary.sh

# 运行
./dist/cerberus
```

✅ **完成！** 以后可以直接运行 `./dist/cerberus`，无需 Python。

---

## 🎮 基本使用

成功运行后，你会看到：

```
--- Cerberus Penetration Testing Tool ---
Connection to C++ core established: Hello, Operator from C++!

Tool is now ready for commands...
```

### 下一步

- 📖 查看[用户手册](user_guide.md)了解详细功能
- 🚀 阅读[完整部署文档](deployment.md)了解高级用法
- 🤝 参与贡献？查看[贡献指南](../CONTRIBUTING.md)

---

## 🔧 遇到问题？

- 容器构建失败：确保已安装 Podman/Docker
- 二进制构建失败：检查是否安装了 CMake 和 C++ 编译器
- 其他问题：查看[故障排除](deployment.md#故障排除)

---

## 📞 获取帮助

- 📋 [FAQ 文档](faq.md)
- 🐛 [提交 Issue](https://github.com/code-symph/Cerberus/issues)
- 💬 [讨论区](https://github.com/code-symph/Cerberus/discussions)
