# Getting started

[MCP for Unity Launcher](../README.md) · [Changelog](../Packages/com.vrclearn.mcp-for-unity-launcher/CHANGELOG.md)

## Installation

Requirements: Unity 2021.3 or later and [uv](https://docs.astral.sh/uv/getting-started/installation/). Launcher depends on MCP for Unity 10.3.x and targets Windows, macOS, and Linux desktop Editors.

### VPM

1. Install uv if it is not already available. Restart Unity after installing it so the Editor can find `uv` and `uvx`.
2. Open the [VPM installation page](https://vrclearn.github.io/MCP-For-Unity-Launcher/) and click **Add to VCC/ALCOMD**, or add this repository URL manually:

   ```text
   https://vrclearn.github.io/MCP-For-Unity-Launcher/index.json
   ```

   This single repository provides **MCP for Unity** and **MCP for Unity Launcher**.
3. In each project's package manager, install **MCP for Unity Launcher** (`com.vrclearn.mcp-for-unity-launcher`). VPM also installs its MCP for Unity dependency from the same repository.
4. Open the project. Use **HTTP Local** in **Window → MCP for Unity** and configure your AI client's HTTP connection once. The default endpoint is `http://127.0.0.1:8080/mcp`.

Launcher then starts the local server and connects the Editor automatically. Initial setup may take longer while uv downloads Python and server dependencies. Your AI client still needs its own MCP connection configuration.

### UPM (any Unity project)

VRChat, VCC, and ALCOMD are not required for UPM installation.

1. Install uv and restart Unity so the Editor can find `uv` and `uvx`.
2. Install **MCP for Unity 10.3.x** in the same project, following the [MCP for Unity installation instructions](https://github.com/VRCLearn/unity-mcp). UPM does not resolve this package's `vpmDependencies`, so install the dependency separately before Launcher.
3. Open **Window → Package Manager**, select **+ → Add package from git URL**, and enter:

   ```text
   https://github.com/VRCLearn/MCP-For-Unity-Launcher.git?path=/Packages/com.vrclearn.mcp-for-unity-launcher#main
   ```

4. Use **HTTP Local** in **Window → MCP for Unity** and configure your AI client's HTTP connection. The default endpoint is `http://127.0.0.1:8080/mcp`.

Install Launcher in each participating project. The Git URL selects the package subdirectory on `main`; use one installation method per project.

If MCP for Unity is missing or its version is incompatible, Launcher opens an installation window with VPM and UPM instructions. It waits for a compatible dependency instead of causing missing-dependency compilation errors. Reopen the instructions from **Window → MCP for Unity Launcher**; Launcher enables automatically after installation and recompilation.

## Using multiple editors

Install both packages in projects A and B and use the same local server address. Open both projects; closing A leaves the shared server available to B. When the last managed editor closes, Launcher stops the server it started after a 10-second grace period.

Open **Window → MCP for Unity Launcher** to view service status, participating editors, and logs. Its management switch applies to the current project.

Use the **Language** selector in either Launcher window to choose English, Japanese, Korean, Traditional Chinese, or Simplified Chinese. The default follows your system language, with English as the fallback; your selection is remembered independently of MCP for Unity across projects. Diagnostic logs and runtime error messages stay in English.

## Scope and current validation

Launcher manages local HTTP services. Remote HTTP configurations stay under their existing management, and existing external servers are reused without taking ownership of their processes.

Version 0.3.0 adds native macOS process identities and Linux/macOS cleanup after supervisor crashes. CI checks process management, C#/Python identity interoperability, and release packaging on all three systems. Unity Editor checks use Windows and Unity 2022.3.22f1; interactive multi-Editor acceptance and native Unity behavior on macOS/Linux remain unverified. See the [verification record](verification.md).
