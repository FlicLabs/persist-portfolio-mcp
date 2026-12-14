#!/usr/bin/env python3
"""Check consistency across client packages, discovery records, and registry manifests."""
import json
from pathlib import Path


def check(condition, message):
    if not condition:
        raise SystemExit(message)


docs = {str(p): json.loads(p.read_text()) for p in Path(".").rglob("*.json")
        if not {".git", "node_modules", ".venv"}.intersection(p.parts)}
catalog = docs["catalog.json"]
name, version = catalog["name"], catalog["version"]
rows = {r["slug"]: r for r in catalog["servers"]}
check(len(rows) == catalog["count"] == len(catalog["servers"]), "Invalid catalog count")
check(set(rows) == {p.parent.name for p in Path("servers").glob("*/server.json")},
      "Server manifests and catalog disagree")
check("glama.json" in docs, "Missing Glama configuration")

for path in ["plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
             ".cursor-plugin/plugin.json"]:
    plugin = docs[path]
    check((plugin["name"], plugin["version"]) == (name, version), path)
for client in ("claude", "cursor"):
    market = docs[f".{client}-plugin/marketplace.json"]
    entry = market["plugins"][0]
    check(entry["name"] == name and entry["source"] in (".", "./"), client)
    if client == "claude":
        check(entry["version"] == market["metadata"]["version"] == version, client)
        check(docs[".claude-plugin/plugin.json"]["privacyPolicyUrl"].startswith("https://"), client)
cursor = docs[".cursor-plugin/plugin.json"]
check(set(cursor["author"]) == {"name", "email"} and Path(cursor["logo"]).is_file(), "Cursor metadata")
codex = docs[".codex-plugin/plugin.json"]
check((codex["mcpServers"], codex["skills"]) == ("./.mcp.json", "./skills/"), "Codex paths")

for path, transport in [(".mcp.json", "http"), ("mcp.json", "streamable-http")]:
    expected = {s: {"type": transport, "url": r["mcp_endpoint"]} for s, r in rows.items()}
    check(docs[path]["mcpServers"] == expected, f"{path} differs from catalog")

for slug in [name, *rows]:
    folder = f"servers/{slug}/" if slug != name else ""
    manifest = docs[folder + "server.json"]
    check(manifest["$schema"] == "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json", slug)
    check(manifest["name"] == "io.github.FlicLabs/" + slug, slug)
    check(all(0 < len(manifest[k]) <= 100 for k in ("title", "description")), slug)
    for icon in manifest.get("icons", []):
        suffix = {"image/png": ".png", "image/svg+xml": ".svg"}.get(icon["mimeType"])
        check(suffix and icon["src"].startswith("https://") and icon["src"].endswith(suffix), slug)
    remote = manifest["remotes"][0]
    check(remote["type"] == "streamable-http" and remote["url"].startswith("https://"), slug)
    if folder:
        row = rows[slug]
        card, mcp = docs[folder + "server-card.json"], docs[folder + "mcp.json"]
        check(remote["url"] == row["mcp_endpoint"] == card["transport"]["endpoint"]
              == mcp["endpoint"] == mcp["mcp_endpoint"], f"{slug} endpoint mismatch")
        for config in (card, mcp):
            check([tool["name"] for tool in config["tools"]] == row["tools"]
                  and len(row["tools"]) == row["tool_count"], f"{slug} tools mismatch")

skill = Path(f"skills/{name}/SKILL.md").read_text()
check(skill.startswith(f"---\nname: {name}\ndescription: ") and "\n---\n" in skill, "Skill metadata")
print(f"Validated {len(docs)} JSON files, {len(rows)} servers and {name} skill.")
