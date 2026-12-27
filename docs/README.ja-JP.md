<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher"><img src="assets/icon.svg" width="84" alt="VRCLearn"></a>
</p>

<p align="center">
  <a href="../README.md">English</a>&nbsp;·&nbsp;<strong>日本語</strong>&nbsp;·&nbsp;<a href="README.ko-KR.md">한국어</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.zh-TW.md">繁體中文</a>
</p>

<h1 align="center">MCP for Unity Launcher</h1>

<p align="center">
  <a href="https://github.com/VRCLearn/unity-mcp">MCP for Unity</a> 用の Unity エディター拡張です。VPM または UPM でインストールできます。Unity プロジェクトを開くとローカルサーバーを自動起動し、複数のエディターで共有しながら稼働を維持します。
</p>

<p align="center">
  <a href="https://vrclearn.github.io/MCP-For-Unity-Launcher/"><img src="assets/buttons/ja-JP/vpm.svg" alt="VPM でインストール"></a>
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="assets/buttons/ja-JP/download.svg" alt=".unitypackage をダウンロード"></a>
  <a href="#install-via-git"><img src="assets/buttons/ja-JP/upm.svg" alt="Git でインストール"></a>
</p>

<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="https://img.shields.io/github/v/release/VRCLearn/MCP-For-Unity-Launcher?label=version&amp;color=0062a0" alt="Version"></a> &nbsp; · &nbsp; Unity 2021.3+ &nbsp; · &nbsp; <a href="guide.ja-JP.md#installation">インストール</a> &nbsp; · &nbsp; <a href="guide.ja-JP.md">はじめに</a>
</p>

- **自動起動**：プロジェクトを開くとサーバーを起動し、Unity のブリッジを接続します。
- **サーバーの共有**：A と B が同じサーバーを使用している場合、A を閉じても B は引き続きサーバーを利用できます。
- **障害からの復旧**：管理対象のサーバーが終了したり応答しなくなったりすると再起動します。監視プロセスが終了した場合も再起動します。

**この動作が必要なすべてのプロジェクトに Launcher をインストールしてください。** MCP for Unity のみをインストールしたプロジェクトでは、従来の起動・終了動作が維持されます。

[uv](https://docs.astral.sh/uv/getting-started/installation/) をインストールして Unity を再起動します。Git または UnityPackage を使う場合は、先に同じプロジェクトに [MCP for Unity 10.3.x](https://github.com/VRCLearn/unity-mcp) をインストールしてください。VPM では依存パッケージが自動でインストールされます。

<a id="install-via-git"></a>

## Git でインストール

Unity で **Window → Package Manager → + → Add package from git URL** を選び、次の URL を貼り付けて **Add** を押します。

```text
https://github.com/VRCLearn/MCP-For-Unity-Launcher.git?path=/Packages/com.vrclearn.mcp-for-unity-launcher
```

## ダウンロードとドキュメント

- [リリース](https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases)：VPM ZIP、UnityPackage、パッケージマニフェストを提供しています。VPM の使用を推奨します。UnityPackage を使用する場合は、MCP for Unity を別途インストールしてください。同じプロジェクトでは 1 種類の配布形式のみを使用してください。
- [開発と公開](development.md)
- [アーキテクチャ](architecture.md)
- [問題の報告](https://github.com/VRCLearn/MCP-For-Unity-Launcher/issues)

## ライセンス

[MIT](../LICENSE)。MCP for Unity は別の依存パッケージであり、その貢献者によって保守されています。
