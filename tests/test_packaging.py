import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "Packages/com.vrclearn.mcp-for-unity-launcher"


class PackageTests(unittest.TestCase):
    def test_package_identity(self):
        manifest = json.loads((PACKAGE / "package.json").read_bytes())
        self.assertEqual(manifest["name"], "com.vrclearn.mcp-for-unity-launcher")
        self.assertEqual(manifest["license"], "MIT")
        self.assertNotIn("zipSHA256", manifest)
        self.assertTrue(manifest["author"]["email"])
        self.assertEqual(set(manifest.get("vpmDependencies", {})), set(["com.coplaydev.unity-mcp"]))
        self.assertEqual(json.loads((ROOT / "source.json").read_bytes())["githubRepos"][0]["packages"], ["com.vrclearn.mcp-for-unity-launcher"])

    def test_launcher_runtime_files(self):
        self.assertTrue((PACKAGE / "Editor/LauncherBootstrap.cs").is_file())
        self.assertTrue(list((PACKAGE / "Editor").rglob("*.py")))
