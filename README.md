# Persist Ventures Portfolio MCP

Connect to 34 public Streamable HTTP servers. The client configurations use 29 gateway routes and five native endpoints, including Congress Atlas. Use the table below to connect just the service you need.

The five native services set their own terms. All 29 gateway servers offer free public lookups. For gateway checkout, choose a plan from `get_pricing_and_checkout` and pass its `slug` as `plan_slug` to `prepare_checkout`. Neither tool charges you. Open the returned link and review pricing and renewal terms before paying. Stripe links include a random sales reference. Never pass credentials or payment details to these tools.

## Paid options for CCI University, ChickStarter and Congress Atlas

Browsing is free. Call `prepare_checkout` with a `plan` ID from its schema. Show the buyer the returned Stripe link and price, labeled one-time or monthly. The buyer reviews and pays on Stripe. The tool never charges a card.

### Request tracking for these services

RSIO, the portfolio dashboard, receives the tool name, client category, duration, error status and, for checkout, plan ID. It receives no search text or tool results. A random reference lets RSIO match payments to checkout links.

## Face Search AI

Compare plans, quote prepaid API credits and get glasses setup instructions at https://www.facesearchai.com/api/mcp. This public endpoint does not search photos or pair devices. Start pairing on your device and approve it at https://www.facesearchai.com/glasses. Keep device codes, keys and photo links out of public MCP requests.

Use `prepare_checkout` for 100, 250, 500, 1,000, 2,500 or 5,000 prepaid API credits. One successful API search uses one credit. The first purchase is at least 100 credits ($50). Eligible customers can buy smaller top-ups online. Review quantity and price before buying. Opening the checkout link cannot charge you. Prepaid API credits are separate from subscriptions and web credits. If you consent to analytics and marketing, a temporary reference in the checkout tab can match a quote to a completed purchase after credits are issued. The report excludes photos, results and account details.

## Install the plugin

For Claude Code, run `/plugin marketplace add FlicLabs/persist-portfolio-mcp`, then `/plugin install persist-portfolio-mcp@persist-portfolio-mcp`. The repository also includes Codex and Cursor plugin manifests, an Open Agent Plugins 1.0.0 manifest and an Agent Skill.

The full plugin configures all 34 servers. Requests go to the selected remote service. Review its data practices before sending information. [Persist privacy policy](https://persist.org/privacy-policy).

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

## All 34 Live Streamable HTTP MCP Endpoints

| App | Category | Tools | Streamable HTTP Endpoint | Links |
| --- | --- | ---: | --- | --- |
| **FamilyUnit** | Docs & Knowledge | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/familyunit/mcp` | [site](https://familyunit.org) · [server.json](servers/familyunit/server.json) |
| **Charitology** | Docs & Knowledge | `7` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/charitology/mcp` | [site](https://charitology.com) · [server.json](servers/charitology/server.json) |
| **MedUnlock** | Docs & Knowledge | `7` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/medunlock/mcp` | [site](https://www.medunlock.org) · [server.json](servers/medunlock/server.json) |
| **FraudBad** | Docs & Knowledge | `7` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/fraudbad/mcp` | [site](https://fraudbad.com) · [server.json](servers/fraudbad/server.json) |
| **Congress Atlas** | Docs & Knowledge | `5` | `https://www.congressatlas.org/api/mcp` | [site](https://www.congressatlas.org) · [server.json](servers/congressatlas/server.json) |
| **Prophet Ventures (Idea Locator)** | Docs & Knowledge | `7` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/prophetventures/mcp` | [site](https://prophetventures.org) · [server.json](servers/prophetventures/server.json) |
| **The Situation Monitor** | Developer Tools | `7` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/thesituationmonitor/mcp` | [site](https://thesituationmonitor.org) · [server.json](servers/thesituationmonitor/server.json) |
| **GeminiLaunch** | Cloud & Infrastructure | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/geminilaunch/mcp` | [site](https://geminilaunch.com) · [server.json](servers/geminilaunch/server.json) |
| **Game of Creators** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/gameofcreators/mcp` | [site](https://www.gameofcreators.com) · [server.json](servers/gameofcreators/server.json) |
| **GIF Studios** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/gifstudios/mcp` | [site](https://gifstudios.com) · [server.json](servers/gifstudios/server.json) |
| **Gifmor** | Agent Workflows | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/gifmor/mcp` | [site](https://gifmor.com) · [server.json](servers/gifmor/server.json) |
| **Swissmote** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/swissmote/mcp` | [site](https://www.swissmote.com) · [server.json](servers/swissmote/server.json) |
| **MAHA Body OS** | Docs & Knowledge | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/mahaos/mcp` | [site](https://www.mahaos.org) · [server.json](servers/mahaos/server.json) |
| **Green Machine** | Docs & Knowledge | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/greeniemachine/mcp` | [site](https://www.greeniemachine.com) · [server.json](servers/greeniemachine/server.json) |
| **PRENK** | Agent Workflows | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/prenk/mcp` | [site](https://prenk.org) · [server.json](servers/prenk/server.json) |
| **Pump Gym** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/pumpgym/mcp` | [site](https://pumpgym.in) · [server.json](servers/pumpgym/server.json) |
| **Teethsi** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/teethsi/mcp` | [site](https://www.teethsi.com) · [server.json](servers/teethsi/server.json) |
| **Bloomscroll** | Docs & Knowledge | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/bloomscroll/mcp` | [site](https://bloomscroll.com) · [server.json](servers/bloomscroll/server.json) |
| **Creatorships** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/creatorships/mcp` | [site](https://www.creatorships.org) · [server.json](servers/creatorships/server.json) |
| **NeighborGood** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/neighborgood/mcp` | [site](https://neighborgood.io) · [server.json](servers/neighborgood/server.json) |
| **WeMotions** | Communication & Mail | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/wemotions/mcp` | [site](https://www.wemotions.app) · [server.json](servers/wemotions/server.json) |
| **MemeMates** | Communication & Mail | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/mememates/mcp` | [site](https://www.mememates.org) · [server.json](servers/mememates/server.json) |
| **ShroomTherapy** | Docs & Knowledge | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/shroomtherapy/mcp` | [site](https://shroomtherapy.org) · [server.json](servers/shroomtherapy/server.json) |
| **DelegateCapital** | Payments & Commerce | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/delegatecapital/mcp` | [site](https://delegatecapital.com) · [server.json](servers/delegatecapital/server.json) |
| **Starter Studio** | Docs & Knowledge | `6` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/starterstudio/mcp` | [site](https://starterstud.io) · [server.json](servers/starterstudio/server.json) |
| **VxC (VIBESxCODED)** | Developer Tools | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/vibescoded/mcp` | [site](https://vibescoded.com) · [server.json](servers/vibescoded/server.json) |
| **MiniVanguard** | Payments & Commerce | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/minivanguard/mcp` | [site](https://www.minivanguard.com) · [server.json](servers/minivanguard/server.json) |
| **AudioSage** | Developer Tools | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/audiosage/mcp` | [site](https://audiosage.org) · [server.json](servers/audiosage/server.json) |
| **Workplete** | Agent Workflows | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/workplete/mcp` | [site](https://workplete.com) · [server.json](servers/workplete/server.json) |
| **Colabio** | Developer Tools | `5` | `https://rsio-portfolio-mcp.cuelayer.workers.dev/colabio/mcp` | [site](https://colabio.org) · [server.json](servers/colabio/server.json) |
| **America V2** | Data & Search | `4` | `https://www.americav2.org/api/mcp` | [site](https://www.americav2.org) · [server.json](servers/americav2/server.json) |
| **CCI University** | Docs & Knowledge | `6` | `https://cci.university/api/mcp` | [site](https://cci.university) · [server.json](servers/cci-university/server.json) |
| **ChickStarter** | Payments & Commerce | `4` | `https://www.chicksstarter.com/api/mcp` | [site](https://www.chicksstarter.com) · [server.json](servers/chicksstarter/server.json) |
| **FaceSearchAI** | Agent Workflows | `5` | `https://www.facesearchai.com/api/mcp` | [site](https://www.facesearchai.com) · [server.json](servers/facesearchai/server.json) |

## Registry publication

Run `python3 scripts/validate.py` and `mcp-publisher validate servers/<slug>/server.json` before release. The registry workflow accepts a directory slug or `all` on main and runs automatically for version tags. For maintainers, the standard workflow skips server slugs registered in any namespace. Use `gateway-updates` only to upgrade matching FlicLabs gateway registry entries from 1.0.0 to 1.1.0. The root `server.json` is a single gateway example and is excluded from publication.

## Machine-Readable Discovery

Use the repository manifests for native endpoints. The following gateway URLs apply only to gateway routes.

- Gateway JSON Index: `https://rsio-portfolio-mcp.cuelayer.workers.dev/index.json`
- Per-App Well-Known Manifest: `https://rsio-portfolio-mcp.cuelayer.workers.dev/<slug>/.well-known/mcp.json`
- Per-App Server Card: `https://rsio-portfolio-mcp.cuelayer.workers.dev/<slug>/.well-known/mcp/server-card.json`
- Gateway Manifest (`2025-12-11`): `https://rsio-portfolio-mcp.cuelayer.workers.dev/<slug>/server.json`
- Full Repository Catalog: [`catalog.json`](catalog.json)

## License

MIT — see [`LICENSE`](LICENSE).
