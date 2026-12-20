"""Check advertised package versions using read-only public metadata requests."""

import json
import os
from pathlib import Path
import re
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from xml.etree import ElementTree


PENDING = json.loads((Path(__file__).resolve().parent.parent / "pending-registries.json").read_text())


def expect_pending(name, probe):
    """Registries listed in pending-registries.json may lag; once they serve
    the release the entry must be deleted to re-enable the strict check."""
    if name not in PENDING:
        probe()
        return
    try:
        probe()
    except HTTPError as exc:
        if exc.code == 404:
            print(f"PENDING ({name}): {PENDING[name]}")
            return
        raise
    sys.exit(f"{name} now serves the release - remove it from pending-registries.json to re-enable the strict check")


def get(url: str) -> bytes:
    headers = {"User-Agent": "voiceml-catalogue-check"}
    if url.startswith("https://api.github.com/") and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        body = response.read()
    print(f"HTTP 200 {url}")
    return body


def verify(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def main() -> None:
    readme = (Path(__file__).resolve().parents[1] / "README.md").read_text()
    sdk_tags = {t.lstrip("v") for _, t in re.findall(r"https://github.com/(voicetel/[^/]+)/releases/tag/(v[\d.]+)", readme)}
    version = max(sdk_tags, key=lambda v: tuple(int(x) for x in v.split(".")))
    pypi = json.loads(get(f"https://pypi.org/pypi/voiceml/{version}/json"))
    verify(pypi["info"]["version"] == version, "PyPI version mismatch")
    def _npm():
        npm = json.loads(get(f"https://registry.npmjs.org/@voicetel.com%2fvoiceml/{version}"))
        verify(npm["name"] == "@voicetel.com/voiceml" and npm["version"] == version, "npm identity/version mismatch")
    expect_pending("npm", _npm)
    go = json.loads(get(f"https://proxy.golang.org/github.com/voicetel/voiceml-go-sdk/@v/v{version}.info"))
    verify(go["Version"] == f"v{version}", "Go proxy version mismatch")
    def _maven():
        pom = ElementTree.fromstring(get(f"https://repo.maven.apache.org/maven2/com/voicetel/voiceml/{version}/voiceml-{version}.pom"))
        verify(pom.findtext("{http://maven.apache.org/POM/4.0.0}version") == version, "Maven version mismatch")
    expect_pending("maven", _maven)
    ruby = json.loads(get(f"https://rubygems.org/api/v2/rubygems/voiceml/versions/{version}.json"))
    verify(ruby["version"] == version, "RubyGems version mismatch")
    php = json.loads(get("https://repo.packagist.org/p2/voicetel/voiceml.json"))
    verify(any(package["version"].removeprefix("v") == version for package in php["packages"]["voicetel/voiceml"]), "Packagist version missing")
    swift = json.loads(get(f"https://api.github.com/repos/voicetel/voiceml-swift/git/ref/tags/v{version}"))
    verify(swift["ref"] == f"refs/tags/v{version}", "Swift tag missing")
    def _nuget():
        versions = json.loads(get("https://api.nuget.org/v3-flatcontainer/voiceml/index.json"))["versions"]
        verify(version in versions, "NuGet version missing")
        # The nuspec records where the package was built from; it must be the official repository.
        nuspec = ElementTree.fromstring(get(f"https://api.nuget.org/v3-flatcontainer/voiceml/{version}/voiceml.nuspec"))
        metadata = next(e for e in nuspec if e.tag.endswith("metadata"))
        fields = {e.tag.split("}")[-1]: e for e in metadata}
        verify(fields["id"].text == "VoiceML" and fields["version"].text == version, "NuGet identity/version mismatch")
        verify(fields["repository"].get("url") == "https://github.com/voicetel/voiceml-csharp-sdk", "NuGet package built from an unexpected repository")
    expect_pending("nuget", _nuget)

    # The client-side RTC SDK has its own version line, advertised by its release link.
    rtc = re.findall(r"https://github.com/voicetel/voiceml-rtc-sdk/releases/tag/v([\d.]+)", readme)
    verify(len(set(rtc)) == 1, "RTC SDK release link missing or inconsistent")
    rtc_npm = json.loads(get(f"https://registry.npmjs.org/@voicetel.com%2fvoiceml-rtc/{rtc[0]}"))
    verify(rtc_npm["name"] == "@voicetel.com/voiceml-rtc" and rtc_npm["version"] == rtc[0], "RTC SDK npm identity/version mismatch")
    verify(f"@voicetel.com/voiceml-rtc@{rtc[0]}/" in readme, "RTC SDK browser bundle URL does not pin the advertised version")

    releases = re.findall(r"https://github.com/(voicetel/[^/]+)/releases/tag/(v[\d.]+)", readme)
    for repo, tag in sorted(set(releases)):
        release = json.loads(get(f"https://api.github.com/repos/{repo}/releases/tags/{tag}"))
        verify(release["tag_name"] == tag and not release["draft"] and not release["prerelease"], f"Release unavailable: {repo} {tag}")
    print("Advertised registry versions and GitHub Releases verified.")


if __name__ == "__main__":
    main()
