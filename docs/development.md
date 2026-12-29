# Development and publishing

The Python supervisor uses the standard library. The Editor assembly references MCP for Unity's public service interfaces. See [architecture](architecture.md) and [verification](verification.md) for implementation details and validation limits.

## Repository layout

- `Packages/com.vrclearn.mcp-for-unity-launcher/`: the installable Unity package, including its manifest, Editor code, supervisor, documentation, license, and stable Unity `.meta` files.
- `tests/`: supervisor, distribution, and Unity integration checks.
- `tools/`: local verification.
- `.github/`: CI workflows.
- `docs/`: development, architecture, validation, and translated installation guidance.

Only the Unity package directory is copied into release archives and local user packages. Repository tests, tools, workflows, and top-level docs are development resources. Python caches and their Unity-generated `.meta` files are excluded from distributions and ignored by Git; normal Unity metadata must be retained to preserve asset GUIDs.

## Local checks and builds

Run from the repository root:

```powershell
dotnet run --project tests/transport-probe/TransportProbe.csproj --configuration Release
python -m unittest discover -s tests -v
python ../VPM-Builder-Action/tools/build_package.py --repository VRCLearn/MCP-For-Unity-Launcher --package Packages/com.vrclearn.mcp-for-unity-launcher --unity-root Assets/MCPForUnityLauncher --root-guid 54e7f9c13b455ab6921e45a542a05f93 --check-listing --output dist
```

To verify optional dependency compilation and the Launcher menu using a licensed Unity Editor, prepare a local MCP for Unity 10.3.0 package folder and run:

```powershell
python tools/verify_unity.py --unity-executable "C:\Program Files\Unity\Hub\Editor\2022.3.22f1\Editor\Unity.exe" --mcp-package "C:\path\to\unity-mcp\MCPForUnity" --output .compile\dependency-check
```

The output directory must be new. This creates isolated projects with and without MCP for Unity, checks compilation, assembly activation, the menu window, and missing-dependency prompt deduplication, and preserves logs. Both scenarios validate the five-language UI, all translation entries and format placeholders, system defaults, saved and invalid choices, immediate setup-window title changes, and generated English diagnostics. The present-dependency scenario also uses upstream bridge and transport services with test transport clients to check automatic project connection, retry delays, stopped-session recovery, endpoint changes, and preservation of upstream reconnection, bounded hung operations, late completion isolation, registration failures, session changes, and configuration transitions. It restores changed EditorPrefs. It modifies no existing Unity project. The supplied MCP package's own dependencies use Unity's normal package resolution. These batch checks do not start Launcher services, open a real WebSocket, or validate the installation buttons and dropdown visually.

To exercise real two-Editor recovery on an independent server port:

```powershell
python tools/verify_recovery.py --unity-executable "C:\Program Files\Unity\Hub\Editor\2022.3.22f1\Editor\Unity.exe" --mcp-package "C:\path\to\MCPForUnity" --server-executable "C:\path\to\mcp-for-unity.exe" --output .compile\two-editor-recovery
```

Use the published MCP for Unity 10.3.0 client and a prepared 10.3.0 server environment. The new output directory receives two generated batch projects, isolated server logs, and `result.json`. A starts before the server; the default 5-second delay includes an unrelated HTTP service that claims to be healthy. The check requires a health probe but no WebSocket request to that service, no premature Ready, and no MCP errors or premature verification warnings. Add `--cold-start-delay 55` to cross the first 45-second deadline and verify automatic retry. Once the real server starts, the check retires A's client while verifying B's session remains intact, then restarts only its own test server and confirms both clients. Generated MCP client copies get a unique EditorPrefs namespace so their temporary URL cannot redirect existing user projects. Production Launcher source and the server protocol remain unchanged. The script never publishes Launcher leases or starts the shared supervisor, and cleans up only its own process trees. Native Unity licensing and package dependency resolution are required.

The .NET lifecycle probe compiles the actual adapter with minimal upstream substitutes. It runs on all CI platforms without Unity licensing; it verifies lifecycle and generation behavior, while the licensed batch checks verify real Unity APIs and WebSockets. Neither substitutes for interactive acceptance on every supported Editor platform.


## Releases

Use Python 3.11 or newer with a sibling checkout of [VPM-Builder-Action](https://github.com/VRCLearn/VPM-Builder-Action). The embedded folder is also the local user package. Run the package workflow manually for a preview. Push a signed tag matching the package version and dated changelog entry to publish the verified archives, manifest and checksums. A tag such as `1.2.3-beta.1` creates a GitHub prerelease and leaves Latest unchanged. Use `1.2.3` for a stable release. The site combines Launcher and unity-mcp through the root `source.json`.
