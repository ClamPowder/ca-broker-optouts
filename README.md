# Canadian Broker Opt-Outs

A machine-readable directory of how to get your personal information off **people-search sites, marketing lists, credit-bureau marketing, B2B contact databases and voters lists that cover Canadians**.

Most opt-out lists are written for the US. Their usual tricks (CCPA requests, optoutprescreen.com, state registries) mostly don't apply here. This directory covers the Canadian routes: carrier unlisting, Canada Post's lists, the CMA Do Not Mail Service, PIPEDA requests to Canadian privacy officers, and voters-list removal.

Every entry names the page its steps were checked against (`source`) and when (`verified`). Every URL is re-checked weekly.

## Start here

| If you want to stop… | Do this |
|---|---|
| Your number and address showing on Canada411 / 411.ca | Ask your phone provider for an unlisted number, then use Canada411's removal form |
| Addressed junk mail | Canada Post's addressed-advertising opt-out, then the CMA Do Not Mail Service |
| Flyers | Canada Post Consumers' Choice: a note on your mailbox |
| Telemarketing | National Do Not Call List |
| Your work profile on ZoomInfo / Apollo / RocketReach | Each one's removal form (see `b2b`) |
| Parties and candidates getting your address | Ask Elections Canada in writing to remove you, and do the same for your province |

Re-do the address-based ones (Canada Post, CMA) every time you move.

## Using the data

`dist/brokers.json`:

```json
{
  "id": "canada-post-addressed",
  "name": "Canada Post (addressed advertising list)",
  "category": "marketing",
  "method": "form",
  "url": "https://www.canadapost-postescanada.ca/info/mc/personal/tools/canadacomplete/default.jsf",
  "phone": "1-800-267-1177",
  "timeline": "Up to 10 business days; …",
  "recurs": "Covers your current address only. Resubmit after every move.",
  "source": "https://www.canadapost-postescanada.ca/…",
  "verified": "2026-12-20",
  "link": {"status": "ok", "checked": "2026-12-21"}
}
```

| Field | Meaning |
|---|---|
| `category` | `people_search`, `b2b`, `marketing`, `ad_tech`, `credit`, `public_records`, `telecom` |
| `method` | `form`, `email`, `phone`, `mail`, `carrier` (fix it at your phone provider), `in_person`, `none` (no direct route: remove the upstream source, or send a PIPEDA request) |
| `covers` | Other entries this opt-out also clears (e.g. Canada411 → 411reverselookup.ca) |
| `requires` | What you'll be asked for: `email`, `phone_call`, `listing_url`, `captcha`, `account`, `id_document`, `signature` |
| `recurs` | When you'll have to do it again |
| `source`, `verified` | Where the steps were checked, and when. `verified: null` means the URL came from another directory and hasn't been walked through yet |
| `link` | Last weekly check: `ok`, `blocked` (refused a script, page probably fine), `dead`, `error` |

[Exposure Watch](https://github.com/ClamPowder/Exposure-Watch) uses this for its broker removals. For deleting accounts rather than broker listings, see [Account Deletions](https://github.com/ClamPowder/Account-Deletions).

## When there's no opt-out

PIPEDA (or Quebec's Law 25, or Alberta's and BC's PIPA) lets you ask any organization what it holds on you and to withdraw consent. It must respond within 30 days. If it ignores you, complain to the [Office of the Privacy Commissioner](https://www.priv.gc.ca/en/report-a-concern/) or your provincial commissioner. Exposure Watch's Deletions tab drafts these letters.

## Contributing

Edit `data/brokers.yaml`, then:

```bash
pip install -r requirements.txt
python build.py && python validate.py && pytest -q
```

Commit `dist/` with your change; CI rejects a stale build. Cite the page you checked in `source` and set `verified` to today. Don't add an opt-out you haven't seen work, and never put a real person's details in an example.

## License

MIT
