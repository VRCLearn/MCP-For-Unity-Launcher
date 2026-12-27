<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher"><img src="docs/assets/icon.svg" width="84" alt="VRCLearn"></a>
</p>

<p align="center">
  <strong>English</strong>&nbsp;·&nbsp;<a href="docs/README.ja-JP.md">日本語</a>&nbsp;·&nbsp;<a href="docs/README.ko-KR.md">한국어</a>&nbsp;·&nbsp;<a href="docs/README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="docs/README.zh-TW.md">繁體中文</a>
</p>

<h1 align="center">MCP for Unity Launcher</h1>

<p align="center">
  A Unity Editor addon for <a href="https://github.com/VRCLearn/unity-mcp">MCP for Unity</a>, installable through VPM or UPM, that starts its local server when you open a Unity project and keeps it running across multiple editors.
</p>

<p align="center">
  <a href="https://vrclearn.github.io/MCP-For-Unity-Launcher/"><img src="docs/assets/buttons/en-US/vpm.svg" alt="Install with VPM"></a>
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="docs/assets/buttons/en-US/download.svg" alt="Download .unitypackage"></a>
  <a href="#install-via-git"><img src="docs/assets/buttons/en-US/upm.svg" alt="Install via Git"></a>
</p>

<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="https://img.shields.io/github/v/release/VRCLearn/MCP-For-Unity-Launcher?label=version&amp;color=0062a0" alt="Version"></a> &nbsp; · &nbsp; Unity 2021.3+ &nbsp; · &nbsp; <a href="docs/guide.en-US.md#installation">Installation</a> &nbsp; · &nbsp; <a href="docs/guide.en-US.md">Getting started</a>
</p>

- **Automatic startup:** open a project to start the server and connect its Unity bridge.
- **Shared service:** when A and B use the same server, closing A keeps B's server running.
- **Recovery:** restart an owned server after it exits or stops responding, and relaunch the supervisor if it fails.

**Install Launcher in every project that needs this behavior.** Projects with only MCP for Unity retain their original startup and shutdown behavior.

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and restart Unity. For Git or UnityPackage, first install [MCP for Unity 10.3.x](https://github.com/VRCLearn/unity-mcp) in the same project. VPM installs the dependency automatically.

## Install via Git

In Unity, choose **Window → Package Manager → + → Add package from git URL**, paste the URL below and select **Add**.

```text
https://github.com/VRCLearn/MCP-For-Unity-Launcher.git?path=/Packages/com.vrclearn.mcp-for-unity-launcher
```

## Downloads and documentation

- [Releases](https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases): VPM ZIP, UnityPackage, and package manifest. Prefer VPM; the UnityPackage requires MCP for Unity to be installed separately. Use one distribution format per project.
- [Development and publishing](docs/development.md)
- [Architecture](docs/architecture.md)
- [Report a problem](https://github.com/VRCLearn/MCP-For-Unity-Launcher/issues)

## License

[MIT](LICENSE). MCP for Unity is a separate dependency maintained by its own contributors.
