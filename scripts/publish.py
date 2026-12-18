"""Publish missing servers or explicitly upgrade verified registrations."""
import json
import os
from pathlib import Path
import subprocess
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import urlopen

REGISTRY = "https://registry.modelcontextprotocol.io"
EXTERNAL = {"charitology", "colabio", "geminilaunch", "swissmote"}


def get(path, allow_missing=False):
    for attempt in range(3):
        try:
            with urlopen(REGISTRY + path, timeout=25) as response:
                return json.load(response)
        except HTTPError as error:
            if allow_missing and error.code == 404:
                return None
            if attempt == 2 or error.code not in (429, 500, 502, 503, 504):
                raise
        except (URLError, TimeoutError):
            if attempt == 2:
                raise
        time.sleep(2 ** (attempt + 1))


def existing(manifest):
    name = manifest["name"]
    slug = name.split("/")[-1]
    version = quote(manifest["version"], safe="")
    detail = f"/v0.1/servers/{quote(name, safe='')}/versions/{version}"
    if get(detail, allow_missing=True) is not None:
        return name
    if slug in EXTERNAL:
        return "io.github.theguysaccount/" + slug
    params = {"search": slug, "limit": 100}
    while True:
        page = get("/v0/servers?" + urlencode(params))
        for item in page["servers"]:
            other = item["server"]["name"]
            if other.split("/")[-1].casefold() == slug.casefold():
                return other
        cursor = page["metadata"].get("nextCursor")
        if not cursor:
            return None
        if cursor == params.get("cursor"):
            raise RuntimeError("Registry cursor did not advance")
        params["cursor"] = cursor


def gateway_update(slug, manifest):
    """Only allow the reviewed release over a matching, active registration."""
    name = "io.github.FlicLabs/" + slug
    remote = [{"type": "streamable-http",
               "url": f"https://rsio-portfolio-mcp.cuelayer.workers.dev/{slug}/mcp"}]
    if slug in EXTERNAL or manifest["remotes"] != remote:
        return False
    if manifest["name"] != name or manifest["version"] != "1.1.0":
        raise ValueError("Unexpected release or namespace")
    record = get(f"/v0.1/servers/{quote(name, safe='')}/versions/latest")
    current = record["server"]
    metadata = record["_meta"]["io.modelcontextprotocol.registry/official"]
    if (current["name"] != name or current["remotes"] != remote
            or not metadata["isLatest"] or metadata["status"] != "active"):
        raise ValueError("Registry record does not match")
    if current["version"] == manifest["version"]:
        return False
    if current["version"] != "1.0.0":
        raise ValueError("Unexpected current version")
    return True


# Releases are constrained to known versions, namespaces and exact HTTPS hosts.
NATIVE = {
    "facesearchai": [
        "1.0.0",
        "1.1.0",
        "https://www.facesearchai.com/api/mcp"
    ],
    "americav2": [
        "1.0.0",
        "1.0.1",
        "https://www.americav2.org/api/mcp"
    ],
    "cci-university": [
        "1.1.0",
        "1.2.0",
        "https://cci.university/api/mcp"
    ],
    "chicksstarter": [
        "1.0.0",
        "1.1.0",
        "https://www.chicksstarter.com/api/mcp"
    ],
    "congressatlas": [
        "1.0.0",
        "1.1.0",
        "https://www.congressatlas.org/api/mcp"
    ]
}


def native_update(slug, manifest):
    if slug not in NATIVE:
        return False
    prior, version, url = NATIVE[slug]
    name = "io.github.FlicLabs/" + slug
    remote = [{"type": "streamable-http", "url": url}]
    repo = "https://github.com/FlicLabs/persist-portfolio-mcp"
    if (manifest["name"] != name or manifest["version"] != version or
            manifest["remotes"] != remote or manifest["repository"]["url"] != repo):
        raise ValueError("Unexpected local release")
    record = get(f"/v0.1/servers/{quote(name, safe='')}/versions/latest")
    current = record["server"]
    meta = record["_meta"]["io.modelcontextprotocol.registry/official"]
    if (current["name"] != name or current["remotes"] != remote or
            current["repository"]["url"] != repo or not meta["isLatest"] or
            meta["status"] != "active" or current["version"] not in (prior, version)):
        raise ValueError("Registry version or identity changed")
    return current["version"] == prior


def main():
    selected = os.getenv("REQUESTED_SERVER") or "all"
    files = {p.parent.name: p for p in sorted(Path("servers").glob("*/server.json"))}
    updates = {"gateway-updates": gateway_update, "native-updates": native_update}.get(selected)
    if selected != "all" and not updates:
        if selected not in files:
            raise SystemExit("Unknown server directory")
        files = {selected: files[selected]}
    failed = []
    for slug, path in files.items():
        try:
            manifest = json.loads(path.read_text())
            if updates:
                if not updates(slug, manifest):
                    print(f"SKIP {slug} outside release or already current")
                    continue
            else:
                match = existing(manifest)
                if match:
                    print(f"SKIP {slug} registered as {match}")
                    continue
            print(f"VALIDATE {slug}")
            subprocess.run(["./mcp-publisher", "validate", path], check=True, timeout=60)
            subprocess.run(["./mcp-publisher", "publish", path], check=True, timeout=90)
            print(f"PUBLISHED {manifest['name']}")
        except Exception as error:
            print(f"::error file={path}::Failed {slug}: {error}")
            failed.append(slug)
    if failed:
        raise SystemExit("Failed servers: " + ", ".join(failed))


if __name__ == "__main__":
    main()
