<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher"><img src="assets/icon.svg" width="84" alt="VRCLearn"></a>
</p>

<p align="center">
  <a href="../README.md">English</a>&nbsp;·&nbsp;<a href="README.ja-JP.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko-KR.md">한국어</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<strong>繁體中文</strong>
</p>

<h1 align="center">MCP for Unity Launcher</h1>

<p align="center">
  這是搭配 <a href="https://github.com/VRCLearn/unity-mcp">MCP for Unity</a> 使用的 Unity 編輯器擴充套件，可透過 VPM 或 UPM 安裝，讓本機 MCP 伺服器隨 Unity 專案自動啟動，並在多個編輯器之間持續運作。
</p>

<p align="center">
  <a href="https://vrclearn.github.io/MCP-For-Unity-Launcher/"><img src="assets/buttons/zh-TW/vpm.svg" alt="透過 VPM 安裝"></a>
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="assets/buttons/zh-TW/download.svg" alt="下載 .unitypackage"></a>
  <a href="#install-via-git"><img src="assets/buttons/zh-TW/upm.svg" alt="透過 Git 安裝"></a>
</p>

<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="https://img.shields.io/github/v/release/VRCLearn/MCP-For-Unity-Launcher?label=version&amp;color=0062a0" alt="Version"></a> &nbsp; · &nbsp; Unity 2021.3+ &nbsp; · &nbsp; <a href="guide.zh-TW.md#installation">安裝</a> &nbsp; · &nbsp; <a href="guide.zh-TW.md">使用指南</a>
</p>

- **自動啟動**：開啟專案後，自動啟動伺服器並連接 Unity 編輯器橋接功能。
- **多編輯器共用**：A 和 B 使用同一個伺服器時，關閉 A 後，B 仍能繼續使用。
- **異常復原**：受管理的伺服器結束或停止回應後會自動重新啟動；監督程序結束後也會重新啟動。

**每個需要這些功能的專案都必須安裝 Launcher。** 只安裝 MCP for Unity 的專案仍沿用原本的啟動與關閉方式。

安裝 [uv](https://docs.astral.sh/uv/getting-started/installation/) 後重新啟動 Unity。使用 Git 或 UnityPackage 時，請先在同一專案中安裝 [MCP for Unity 10.3.x](https://github.com/VRCLearn/unity-mcp)。使用 VPM 時會自動安裝此相依套件。

<a id="install-via-git"></a>

## 透過 Git 安裝

在 Unity 中選擇 **Window → Package Manager → + → Add package from git URL**，貼上下方網址並按下 **Add**。

```text
https://github.com/VRCLearn/MCP-For-Unity-Launcher.git?path=/Packages/com.vrclearn.mcp-for-unity-launcher
```

## 下載與文件

- [版本下載](https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases)：包含 VPM ZIP、UnityPackage 和套件資訊清單。建議使用 VPM；匯入 UnityPackage 時，需要另外安裝 MCP for Unity。同一個專案請只使用一種安裝格式。
- [開發與發布](development.md)
- [架構](architecture.md)
- [回報問題](https://github.com/VRCLearn/MCP-For-Unity-Launcher/issues)

## 授權條款

[MIT](../LICENSE)。MCP for Unity 是獨立的相依套件，由其貢獻者維護。
