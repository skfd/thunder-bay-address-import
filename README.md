# thunder-bay-address-import

The **Thunder Bay city checkout** of the address-import family — city #10,
scaffolded 2026-08-16 by the breadth-first onboarding loop (engine
`future-work/multi-city/onboarding-queue.md`). Status: **import picked
2026-11-07** — the next city after Toronto and Guelph. **Announced
2026-11-08**: [wiki proposal](https://wiki.openstreetmap.org/wiki/Thunder_Bay/Address_Import),
[forum thread](https://community.openstreetmap.org/t/thunder-bay-address-import-proposal-for-review/149917), letter to Fort William First Nation. The review window
closed 2026-11-23 with no objection open. **Pilot uploaded 2026-12-01**:
[changeset 192690374](https://www.openstreetmap.org/changeset/192690374), 494
addresses in `mckellar-sw-sw-ne`; a one-week hold runs to 2026-12-08, then
ward by ward. What to do next, in order:
[`IMPORT_CHECKLIST.md`](IMPORT_CHECKLIST.md). The texts as sent are in
[`drafts/`](drafts/).

> Thunder Bay is on the traditional lands of the Anishinaabe peoples, including Fort William First Nation, within the Robinson-Superior Treaty territory, and is part of the historic Métis homeland. First Nations should have more say in, and more ownership of, how their traditional lands beyond their reserves are developed, including the land Thunder Bay stands on.
> (The first sentence adapts the City of Thunder Bay's [Deepening Understanding](https://www.thunderbay.ca/city-hall/indigenous-relations/deepening-understanding/) page.)

## Decisions (2026-11-07)

- **Fort William First Nation's addresses are not imported** (decided
  2026-11-30, replacing the 2026-11-07 decision to include them as their own
  gated phase). The City's layer carries 378 FWFN rows (`CITY = 'FWFN'`). It
  is our decision and does not speak for the Nation; the letter of
  2026-11-08 ([`drafts/fwfn-letter.md`](drafts/fwfn-letter.md)) went out
  before it, and the decision does not wait on its answer. The rows already
  sit apart: outside every ward polygon, so `[city] orphan_name` puts them in
  their own 9 tiles, named "Fort William First Nation". `config.toml`
  `[municipality] exclude = ["FWFN"]` also keeps them out of ingest, so
  running those tiles only makes empty runs.
- **One wiki proposal.** Its Fort William First Nation section says the
  phase was dropped and why. There is no Canadian OSM precedent for importing
  on reserve land either way (research 2026-11-07, sources in the letter
  draft).
- **"Squaw Bay Rd" is not uploaded.** 84 FWFN addresses are on it in the
  City's data. The word is a slur and much of Canada has been renaming it.
  The road is on FWFN land, so dropping the FWFN phase settles it.
- **The tiles are frozen for the whole import** (decided 2026-11-08). Tile
  ids don't survive a rebuild, so `[tiles] frozen` in `config.toml` stops
  `tiles_build`. The 122 tiles of 2026-11-08 are committed in
  [`frozen-tiles/`](frozen-tiles/).
- **Land acknowledgement** in the wiki page and the forum post (above). It
  names the land and Fort William First Nation, and the treaty only as a
  place: no signatories, no year (decided 2026-11-08). Its second sentence
  is ours, not the City's: First Nations should have more say in, and more
  ownership of, how their traditional lands beyond their reserves are
  developed, the city included. The credit says so, so the
  City isn't read as its source. It claims nothing on FWFN's behalf; the
  letter is unanswered. FWFN's website publishes no acknowledgement of its
  own. Like the City's, it names no specific Métis organisation.

The pipeline lives in the engine repo,
[`address-importer-friend`](https://github.com/skfd/address-importer-friend)
(see its README for setup). This repo carries only Thunder Bay's
`config.toml`, credentials (`.env.*`, gitignored, from the `.example`
files), and — locally, gitignored — `data/` with the OSM extract and
`data/thunder-bay/tool.db`.

```bash
cd ../address-importer-friend
python run.py --city-dir ../thunder-bay-address-import
```

Source data: City of Thunder Bay municipal addresses via the sibling
[`ontario-address-changes`](https://github.com/skfd/ontario-address-changes)
tracker (`data/thunder-bay/thunder-bay.db`, 45,098 active rows / 44,022
civic addresses at snapshot 17, 2026-07-24). The survey's 2–3% way-share
and high missing rate make it a likely import target.

Thunder Bay was the portfolio survey's poster child for the
name-component-only street (canonical `street` = "BAILEY", 0% typed):
`street_from = "props:ROOT"` projects "BAILEY AVE" / "JAMES ST S" directly.
Its integer number column drops house qualifiers ("963" vs "963 1/2") — the
`number_from = "props:ADDRESS"` spec was added to the engine for it
(2026-08-16). No unit field exists (confirmed). **The FWFN question**: the
city layer publishes 378 Fort William First Nation addresses — a separate
jurisdiction; they surface as the exact orphan set of the 7-ward tile
fabric (99.16% coverage otherwise). Resolved 2026-11-30: not imported.
Thunder Bay amalgamated Port Arthur and Fort William in 1970.

Entry state probed 2026-08-16 (`onboarding/entry-state-2026-08-16.json`):
**greenfield, the purest CanVec profile in the portfolio** — 985 of 1,006
sampled elements are CanVec 6.0 loose nodes (98% nodes, 16 ways), quiet
since Matthew Darwin's 2018 rename retag; the only steady local is
`eireidium` (POI mapping, 2022). No import tags, no wiki page, no recent
activity. Arguably the cleanest import target in the queue. Contacts:
Matthew Darwin, eireidium.

Before any production upload: wiki proposal page, forum announcement, and
feedback window per the
[OSM Import Guidelines](https://wiki.openstreetmap.org/wiki/Import/Guidelines)
— Toronto's [`IMPORT_PROPOSAL.mediawiki`](https://github.com/toronto-maps/toronto-2-address-import/blob/main/IMPORT_PROPOSAL.mediawiki)
is the template.

MIT licensed.
