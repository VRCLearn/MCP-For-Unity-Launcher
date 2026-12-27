<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher"><img src="assets/icon.svg" width="84" alt="VRCLearn"></a>
</p>

<p align="center">
  <a href="../README.md">English</a>&nbsp;·&nbsp;<a href="README.ja-JP.md">日本語</a>&nbsp;·&nbsp;<strong>한국어</strong>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.zh-TW.md">繁體中文</a>
</p>

<h1 align="center">MCP for Unity Launcher</h1>

<p align="center">
  <a href="https://github.com/VRCLearn/unity-mcp">MCP for Unity</a>를 위한 Unity 에디터 확장 패키지이며, VPM 또는 UPM으로 설치할 수 있습니다. Unity 프로젝트를 열면 로컬 서버를 자동으로 시작하고, 여러 에디터가 서버를 공유하는 동안 계속 실행되도록 유지합니다.
</p>

<p align="center">
  <a href="https://vrclearn.github.io/MCP-For-Unity-Launcher/"><img src="assets/buttons/ko-KR/vpm.svg" alt="VPM으로 설치"></a>
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="assets/buttons/ko-KR/download.svg" alt=".unitypackage 다운로드"></a>
  <a href="#install-via-git"><img src="assets/buttons/ko-KR/upm.svg" alt="Git으로 설치"></a>
</p>

<p align="center">
  <a href="https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases/latest"><img src="https://img.shields.io/github/v/release/VRCLearn/MCP-For-Unity-Launcher?label=version&amp;color=0062a0" alt="Version"></a> &nbsp; · &nbsp; Unity 2021.3+ &nbsp; · &nbsp; <a href="guide.ko-KR.md#installation">설치</a> &nbsp; · &nbsp; <a href="guide.ko-KR.md">시작하기</a>
</p>

- **자동 시작**: 프로젝트를 열면 서버를 시작하고 Unity 브리지를 연결합니다.
- **서버 공유**: A와 B가 같은 서버를 사용할 때 A를 닫아도 B는 서버를 계속 사용할 수 있습니다.
- **장애 복구**: 관리 대상 서버가 종료되거나 응답하지 않으면 다시 시작합니다. 감독 프로세스가 종료된 경우에도 다시 시작합니다.

**이 기능이 필요한 모든 프로젝트에 Launcher를 설치하세요.** MCP for Unity만 설치된 프로젝트는 기존의 시작 및 종료 동작을 유지합니다.

[uv](https://docs.astral.sh/uv/getting-started/installation/)를 설치하고 Unity를 다시 시작하세요. Git 또는 UnityPackage를 사용하려면 먼저 같은 프로젝트에 [MCP for Unity 10.3.x](https://github.com/VRCLearn/unity-mcp)를 설치하세요. VPM에서는 이 의존성이 자동으로 설치됩니다.

<a id="install-via-git"></a>

## Git으로 설치

Unity에서 **Window → Package Manager → + → Add package from git URL** 을 선택하고 아래 URL을 붙여넣은 후 **Add** 를 누릅니다.

```text
https://github.com/VRCLearn/MCP-For-Unity-Launcher.git?path=/Packages/com.vrclearn.mcp-for-unity-launcher
```

## 다운로드 및 문서

- [릴리스](https://github.com/VRCLearn/MCP-For-Unity-Launcher/releases): VPM ZIP, UnityPackage, 패키지 매니페스트를 제공합니다. VPM 사용을 권장합니다. UnityPackage를 사용할 경우 MCP for Unity를 별도로 설치해야 합니다. 한 프로젝트에서는 한 가지 배포 형식만 사용하세요.
- [개발 및 배포](development.md)
- [아키텍처](architecture.md)
- [문제 보고](https://github.com/VRCLearn/MCP-For-Unity-Launcher/issues)

## 라이선스

[MIT](../LICENSE). MCP for Unity는 별도의 종속 패키지이며 해당 기여자들이 유지 관리합니다.
