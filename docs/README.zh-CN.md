<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher"><img src="assets/icon.svg" width="84" alt="VRCLearn"></a>
</p>

<p align="center">
  <a href="../README.md">English</a>&nbsp;·&nbsp;<a href="README.ja-JP.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko-KR.md">한국어</a>&nbsp;·&nbsp;<strong>简体中文</strong>&nbsp;·&nbsp;<a href="README.zh-TW.md">繁體中文</a>
</p>

<h1 align="center">MCP for Unity Launcher</h1>

<p align="center">
  这是配合 <a href="https://github.com/VRCLearn/unity-mcp">MCP for Unity</a> 使用的 Unity 编辑器扩展包，可通过 VPM 或 UPM 安装，让本地 MCP 服务随 Unity 项目自动启动，并在多个编辑器之间持续运行。
</p>

<p align="center">
  <a href="https://vrclearn.github.io/MCP-For-Unity-Launcher/"><img src="assets/buttons/zh-CN/vpm.svg" alt="通过 VPM 安装"></a>
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="assets/buttons/zh-CN/download.svg" alt="下载 .unitypackage"></a>
  <a href="#install-via-git"><img src="assets/buttons/zh-CN/upm.svg" alt="通过 Git 安装"></a>
</p>

<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="https://img.shields.io/github/v/release/VRCLearn/MCP-For-Unity-Launcher?label=version&amp;color=0062a0" alt="Version"></a> &nbsp; · &nbsp; Unity 2021.3+ &nbsp; · &nbsp; <a href="guide.zh-CN.md#installation">安装</a> &nbsp; · &nbsp; <a href="guide.zh-CN.md">使用指南</a>
</p>

- **自动启动**：打开项目后，自动启动 MCP 服务并连接 Unity 编辑器。
- **多编辑器共用**：A 和 B 使用同一服务时，关闭 A，B 仍能继续使用。
- **异常恢复**：受管理的服务退出或停止响应后自动重启；守护进程退出后，由仍在运行的编辑器重新启动。

**每个需要这些功能的项目都必须安装 Launcher。** 只安装 MCP for Unity 的项目仍沿用原来的启动和关闭方式。

安装 [uv](https://docs.astral.sh/uv/getting-started/installation/) 后重启 Unity。使用 Git 或 UnityPackage 时，请先在同一项目中安装 [MCP for Unity 10.3.x](https://github.com/VRCLearn/unity-mcp)。使用 VPM 时会自动安装该依赖。

<a id="install-via-git"></a>

## 通过 Git 安装

在 Unity 中选择 **Window → Package Manager → + → Add package from git URL**，粘贴下方地址并点击 **Add**。

```text
https://github.com/VRCLearn/MCP-For-Unity-Launcher.git?path=/Packages/com.vrclearn.mcp-for-unity-launcher
```

## 下载与文档

- [版本下载](https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases)：包含 VPM ZIP、UnityPackage 和包信息。推荐使用 VPM；导入 UnityPackage 时需要单独安装 MCP for Unity。同一项目只使用一种安装方式。
- [开发与发布](development.md)
- [实现原理](architecture.md)
- [反馈问题](https://github.com/VRCLearn/MCP-For-Unity-Launcher/issues)

## 许可证

[MIT](../LICENSE)。MCP for Unity 是独立依赖，由其贡献者维护。
