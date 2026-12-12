# Persist Ventures Portfolio MCP Gateway

30 live, zero-auth **Streamable HTTP MCP** servers (`JSON-RPC 2.0`, `protocolVersion: 2025-03-26`, zero cookies) hosted on Cloudflare Workers at [`https://rsio-portfolio-mcp.cuelayer.workers.dev`](https://rsio-portfolio-mcp.cuelayer.workers.dev).

Every server executes real live HTTP lookups against its public website/API/sitemap/JSON feeds and returns verified official pricing and Stripe Checkout URLs.

## Quick Install (Pick Any Server `<slug>`)

### Claude Code
```bash
claude mcp add --transport http prophetventures https://rsio-portfolio-mcp.cuelayer.workers.dev/prophetventures/mcp
```

### OpenAI Codex
```bash
codex mcp add prophetventures --url https://rsio-portfolio-mcp.cuelayer.workers.dev/prophetventures/mcp
```

### Cursor / Windsurf / VS Code Copilot / Cline / Antigravity
```json
{
  "mcpServers": {
    "prophetventures": {
      "type": "streamable-http",
      "url": "https://rsio-portfolio-mcp.cuelayer.workers.dev/prophetventures/mcp"
    }
  }
}
```

### Agent Skill (`skills.sh`)
```bash
npx skills add FlicLabs/persist-portfolio-mcp
```

## All 30 Live Streamable HTTP MCP Endpoints

| App | Category | Tools | Streamable HTTP Endpoint | Links |
| --- | --- | ---: | --- | --- |
| **FamilyUnit** | Docs & Knowledge | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/familyunit/mcp` | [site](https://familyunit.org) · [server.json](servers/familyunit/server.json) |
| **Charitology** | Docs & Knowledge | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/charitology/mcp` | [site](https://charitology.com) · [server.json](servers/charitology/server.json) |
| **MedUnlock** | Docs & Knowledge | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/medunlock/mcp` | [site](https://www.medunlock.org) · [server.json](servers/medunlock/server.json) |
| **FraudBad** | Docs & Knowledge | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/fraudbad/mcp` | [site](https://fraudbad.com) · [server.json](servers/fraudbad/server.json) |
| **Congress Atlas** | Docs & Knowledge | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/congressatlas/mcp` | [site](https://www.congressatlas.org) · [server.json](servers/congressatlas/server.json) |
| **Prophet Ventures (Idea Locator)** | Docs & Knowledge | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/prophetventures/mcp` | [site](https://prophetventures.org) · [server.json](servers/prophetventures/server.json) |
| **The Situation Monitor** | Developer Tools | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/thesituationmonitor/mcp` | [site](https://thesituationmonitor.org) · [server.json](servers/thesituationmonitor/server.json) |
| **GeminiLaunch** | Cloud & Infrastructure | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/geminilaunch/mcp` | [site](https://geminilaunch.com) · [server.json](servers/geminilaunch/server.json) |
| **Game of Creators** | Payments & Commerce | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/gameofcreators/mcp` | [site](https://www.gameofcreators.com) · [server.json](servers/gameofcreators/server.json) |
| **GIF Studios** | Payments & Commerce | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/gifstudios/mcp` | [site](https://gifstudios.com) · [server.json](servers/gifstudios/server.json) |
| **Gifmor** | Agent Workflows | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/gifmor/mcp` | [site](https://gifmor.com) · [server.json](servers/gifmor/server.json) |
| **Swissmote** | Payments & Commerce | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/swissmote/mcp` | [site](https://www.swissmote.com) · [server.json](servers/swissmote/server.json) |
| **MAHA Body OS** | Docs & Knowledge | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/mahaos/mcp` | [site](https://www.mahaos.org) · [server.json](servers/mahaos/server.json) |
| **Green Machine** | Docs & Knowledge | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/greeniemachine/mcp` | [site](https://www.greeniemachine.com) · [server.json](servers/greeniemachine/server.json) |
| **PRENK** | Agent Workflows | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/prenk/mcp` | [site](https://prenk.org) · [server.json](servers/prenk/server.json) |
| **Pump Gym** | Payments & Commerce | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/pumpgym/mcp` | [site](https://pumpgym.in) · [server.json](servers/pumpgym/server.json) |
| **Teethsi** | Payments & Commerce | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/teethsi/mcp` | [site](https://www.teethsi.com) · [server.json](servers/teethsi/server.json) |
| **Bloomscroll** | Docs & Knowledge | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/bloomscroll/mcp` | [site](https://bloomscroll.com) · [server.json](servers/bloomscroll/server.json) |
| **Creatorships** | Payments & Commerce | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/creatorships/mcp` | [site](https://www.creatorships.org) · [server.json](servers/creatorships/server.json) |
| **NeighborGood** | Payments & Commerce | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/neighborgood/mcp` | [site](https://neighborgood.io) · [server.json](servers/neighborgood/server.json) |
| **WeMotions** | Communication & Mail | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/wemotions/mcp` | [site](https://www.wemotions.app) · [server.json](servers/wemotions/server.json) |
| **MemeMates** | Communication & Mail | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/mememates/mcp` | [site](https://www.mememates.org) · [server.json](servers/mememates/server.json) |
| **ShroomTherapy** | Docs & Knowledge | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/shroomtherapy/mcp` | [site](https://shroomtherapy.org) · [server.json](servers/shroomtherapy/server.json) |
| **DelegateCapital** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/delegatecapital/mcp` | [site](https://delegatecapital.com) · [server.json](servers/delegatecapital/server.json) |
| **Starter Studio** | Docs & Knowledge | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/starterstudio/mcp` | [site](https://starterstud.io) · [server.json](servers/starterstudio/server.json) |
| **VxC (VIBESxCODED)** | Developer Tools | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/vibescoded/mcp` | [site](https://vibescoded.com) · [server.json](servers/vibescoded/server.json) |
| **MiniVanguard** | Payments & Commerce | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/minivanguard/mcp` | [site](https://www.minivanguard.com) · [server.json](servers/minivanguard/server.json) |
| **AudioSage** | Developer Tools | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/audiosage/mcp` | [site](https://audiosage.org) · [server.json](servers/audiosage/server.json) |
| **Workplete** | Agent Workflows | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/workplete/mcp` | [site](https://workplete.com) · [server.json](servers/workplete/server.json) |
| **Colabio** | Developer Tools | `4` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/colabio/mcp` | [site](https://colabio.org) · [server.json](servers/colabio/server.json) |

## Machine-Readable Discovery

- Gateway JSON Index: `https://rsio-portfolio-mcp.cuelayer.workers.dev/index.json`
- Per-App Well-Known Manifest: `https://rsio-portfolio-mcp.cuelayer.workers.dev/<slug>/.well-known/mcp.json`
- Per-App Server Card: `https://rsio-portfolio-mcp.cuelayer.workers.dev/<slug>/.well-known/mcp/server-card.json`
- Per-App Official Registry Manifest (`2025-12-11`): `https://rsio-portfolio-mcp.cuelayer.workers.dev/<slug>/server.json`
- Full Repository Catalog: [`catalog.json`](catalog.json)

## License

MIT — see [`LICENSE`](LICENSE).
