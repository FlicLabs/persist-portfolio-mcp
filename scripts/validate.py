#!/usr/bin/env python3
import glob, json, os, sys

errors = []
for path in ["catalog.json", "server.json", "glama.json", ".mcp.json", "mcp.json"]:
    try:
        json.load(open(path, encoding="utf-8"))
    except Exception as e:
        errors.append(f"{path}: {e}")

cat = json.load(open("catalog.json", encoding="utf-8"))
if cat.get("count") != 30 or len(cat.get("servers", [])) != 30:
    errors.append(f"Expected 30 servers in catalog.json, got {len(cat.get('servers', []))}")

for p in sorted(glob.glob("servers/*/server.json")):
    d = json.load(open(p, encoding="utf-8"))
    if d.get("$schema") != "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json":
        errors.append(f"{p}: unexpected $schema")
    if len(d.get("description", "")) > 100:
        errors.append(f"{p}: description exceeds 100 chars")
    remotes = d.get("remotes") or []
    if not remotes or remotes[0].get("type") != "streamable-http":
        errors.append(f"{p}: missing streamable-http remote")

for p in sorted(glob.glob("servers/*/mcp.json")) + sorted(glob.glob("servers/*/server-card.json")):
    try:
        json.load(open(p, encoding="utf-8"))
    except Exception as e:
        errors.append(f"{p}: {e}")

skill_md = open("skills/persist-portfolio-mcp/SKILL.md", encoding="utf-8").read()
if not skill_md.startswith("---\nname: persist-portfolio-mcp\n"):
    errors.append("SKILL.md missing valid frontmatter")

if errors:
    print("VALIDATION FAILED:", *errors, sep="\n  - ")
    sys.exit(1)
print(f"Validated 30 server manifests, root configs, and SKILL.md cleanly.")
