# Thunder Bay import checklist

The order to do things in, from picking the city (2026-11-07) to the last
upload. Each step says who does it: **you** (the operator), or **Claude** in a
session. Ticked steps are done.

Where things are:
- the decisions behind this list: [README](README.md#decisions-2026-11-07);
- the wiki page draft: [`IMPORT_PROPOSAL.mediawiki`](IMPORT_PROPOSAL.mediawiki);
- the forum post and letters: [`drafts/`](drafts/).

## Phase 0 — Data and baseline (Claude)

- [x] **1.** Decide on Fort William First Nation: included, as its own gated
      phase (README). **Superseded 2026-11-30: not imported.**
- [x] **2.** Name the FWFN tiles: `[city] orphan_name`, engine `ac0834ce`.
- [x] **3.** Refresh the OSM extract and build the tiles (2026-11-08). The
      extract is the 2026-11-06 Geofabrik PBF. 122 tiles. All 378 FWFN rows
      are in 9 FWFN-only tiles. Getting there took two engine fixes
      (`7ba960ed`): small FWFN tiles were being merged into Westfort tiles,
      and Westfort's tile polygon had lost the hole around FWFN land.
- [x] **4.** Baseline over every tile (2026-11-08): 45,098 candidates; 322
      MATCH, 27 MATCH_FAR, **44,740 MISSING** (44,379 City + 361 FWFN), 9
      skipped for having no civic number (engine `f46ba360`); 894 waiting
      for review. Numbers filled into the drafts.

Found on the way, and now in the drafts:
- **OSM's Thunder Bay addressing is CanVec interpolation.** 6,604 range
  ways, whose endpoints are 12,763 of the 12,950 address nodes. The engine
  ignores endpoints when matching, so nearly every City address is MISSING,
  and the new points would sit alongside the ranges. The wiki draft proposes
  points first, then retiring fully covered ranges as a separate reviewed
  step (§ CanVec interpolation).
- **"Squaw Bay Road" is already in OSM**, on 2 CanVec nodes on FWFN land.
- **4 City addresses sit exactly on an edge between two ward tiles**:
  147 Amelia St W, 502 Norah St S, 130 Inglewood Cres, 111 Machar Ave. They
  are in two runs each, so upload them from one run and reject them in the
  other.

## Phase 1 — Read the baseline (you, ~1 hour)

- [ ] **5.** Open the engine on this checkout and look at the map and the
      biggest tiles: `cd ../address-importer-friend && python run.py --city-dir ../thunder-bay-address-import`.
      Is the gap where you'd expect it?
- [ ] **6.** Read one dense tile's review queue end to end, especially
      `MATCH_FAR` and `nearby_street_mismatch`. That's where CanVec spelling
      variants will show.
- [x] **7.** Pilot tile: `mckellar-sw-sw-ne`, downtown Fort William, 495
      candidates, 493 missing (confirmed 2026-11-08).

## Phase 2 — Decisions only you can make

- [x] **8.** ~~FWFN wait: 30 days; no reply means Phase 3 is skipped
      (2026-11-08).~~ Moot: FWFN is not imported (2026-11-30).
- [x] **9.** `270-1` numbers: split into `addr:housenumber` + `addr:unit`
      (2026-11-08). Engine `32528ac8`, `[source_fields] unit =
      "number-after-hyphen"`, `[units] policy = "per-door-or-collapse"`. The
      14 Caribou Cres rows are 14 door nodes; nothing else moved.
- [x] **9a.** CanVec ranges: the import doesn't touch interpolation. Cleanup
      comes later through against-interpolation (MapRoulette, line by line),
      with its own forum post. Needs a `config.thunder-bay.toml` there when
      the time comes.
- [x] **9b.** Land acknowledgement: version D (2026-11-08). It names the land
      and FWFN, mentions the treaty only as a place, and adds our own
      sentence: First Nations should have more say in, and ownership of, how
      their traditional lands beyond their reserves are developed.
- [x] **9c.** [Contributors#Canada](https://wiki.openstreetmap.org/wiki/Contributors#Canada):
      the Thunder Bay entry now carries the licence's required sentence and
      the new licence URL (saved by Skfd 2026-11-08 18:32 UTC).
- [ ] **10.** Read all four drafts. Change anything that doesn't sound like you.

## Phase 3 — Engine work before announcing (Claude)

- [x] **11.** **Engine TODO §7: tile ids must survive a rebuild.** Decided
      2026-11-08: freeze Thunder Bay's tiles for the whole import, instead of
      building re-association. `[tiles] frozen` in `config.toml` makes
      `tiles_build` refuse to run (engine `d83652e1`). The 122 tiles of
      2026-11-08 stay. A copy is in [`frozen-tiles/`](frozen-tiles/). If
      `data/` is lost, copy `tiles.json` back to `data/thunder-bay/` and
      `meta.json` to `data/thunder-bay/tiles/`. New snapshots still reach
      new runs through each tile's polygon. Only `/map`'s address counts go
      stale.
- [x] **12.** The 9 `fort-william-first-nation-*` runs from the baseline were
      deleted the same night (2026-11-08), so the review UI holds no FWFN
      candidate one click from upload. Their numbers are kept in step 4 (361
      missing, 8 skipped). FWFN is not imported (2026-11-30): re-running
      those tiles now makes empty runs (step 19).

## Phase 4 — Outreach (you)

Order matters: FWFN and the local mappers hear from you before the forum does.
Only step 10 has to come first, because these go out under your name. Steps 5
and 6 gate the pilot upload (step 18), not the outreach, so do them during the
FWFN wait and the forum window (decided 2026-11-08).

All of it went out the same night, 2026-11-08, rather than spread over days.

- [x] **13.** Wiki page published 2026-11-08 (04:33 UTC):
      <https://wiki.openstreetmap.org/wiki/Thunder_Bay/Address_Import>,
      status Proposed. `IMPORT_PROPOSAL.mediawiki` matches what was saved.
- [x] **13a.** Listed on [Import/Catalogue](https://wiki.openstreetmap.org/wiki/Import/Catalogue)
      under Ongoing Imports, Semi-Automated, status Proposed (2026-11-08).
- [x] **14.** FWFN letter sent 2026-11-08 from the maintainer address. The
      import no longer waits on it (2026-11-30).
- [x] **15.** Notes to Matthew Darwin and eireidium sent from `skfd`
      2026-11-08 (04:35 UTC).
- [x] **16.** Forum announcement posted 2026-11-08:
      <https://community.openstreetmap.org/t/thunder-bay-address-import-proposal-for-review/149917>. The 14-day window closes **2026-11-22**.
- [x] **17.** `[export] import_plan` in `config.toml` is the wiki URL, set
      2026-11-08 ahead of publishing; the drafts carry the same link.

## Phase 5 — Production, City only

- [x] **17a.** Pilot prepared (Claude, 2026-11-30):
      - Review window: the forum thread's 6 posts are all answered, the wiki
        has no talk page and no edits by others, and the window closed
        2026-11-23.
      - `.env.prod`: the same prod OAuth app as Toronto and Guelph, with fresh
        `FLASK_SECRET_KEY` and `FERNET_KEY`. `tool.db` backed up to
        `data/thunder-bay/pre-pilot-2026-11-30/`.
      - OSM extract refreshed to Geofabrik 2026-11-30. The address counts are
        unchanged since 11-06.
      - **Pilot = run 123** (`mckellar-sw-sw-ne-batch-2026-11-30`, source
        snapshot 71, identical to the 11-30 feed). Run 83 (11-08) is
        superseded and has the same 495 candidates: **don't upload 83.**
      - 534 McKellar St N (MATCH_FAR) is approved. Its 17 m "match" is
        node 9912549138, an address copied by accident into a river outline
        in 2022. Strip that vertex's address tags by hand from `skfd`, **before
        the pilot upload**. Otherwise the pilot adds a third 534 node.
      - 660 Balmoral is rejected: it is already on the Napa Auto Parts node.
      - Payload checked (484 approved before spot checks):
        - every node gets `source:addr=City of Thunder Bay Open Data`;
        - no `addr:city`, no postcode, no unit;
        - qualifiers are kept (`320 1/2`, `1023A`);
        - all 21 street names match an OSM road exactly;
        - changeset comment and `import_plan` are right.
      - Live Overpass check of the pilot area at 2026-12-01 03:52 UTC: no
        address edited since 11-06.
- [x] **18.** Pilot uploaded 2026-12-01 05:20 UTC from `skfd imports`:
      [changeset 192690374](https://www.openstreetmap.org/changeset/192690374),
      494 nodes created (run 123: 494 uploaded, 660 Balmoral rejected). The
      534 McKellar river-outline vertex was stripped from `skfd` first. The
      first attempt failed on Thunder Bay's `syn:` ids before sending
      anything (engine `e5459425` fixed it) and the retry reused the same
      changeset.
      - Forum reply posted 2026-12-01:
        [post 7](https://community.openstreetmap.org/t/thunder-bay-address-import-proposal-for-review/149917/7).
      - Wiki proposal republished as In progress, with the changeset.
      - Import/Catalogue entry: In progress, start 2026-12-01; its source tag
        corrected to `source:addr` and its FWFN note to "not imported".
      - **One-week hold ends 2026-12-08.**
- [ ] **19.** One-week hold. Then ward by ward, one tile per changeset, at most
      one a minute. `run_for_all` is safe for FWFN since 2026-11-30:
      `[municipality] exclude = ["FWFN"]` in `config.toml` (engine `25ff0812`)
      keeps every FWFN row out of ingest. It still creates the 9
      `fort-william-first-nation-*` runs, but they are empty. A throwaway run
      of one of them ingested 0 candidates and audited
      `municipality_excluded: 61`, and was deleted. Leave the empty runs be:
      the engine has no single-run delete, and its only helper,
      `delete_all_runs`, wipes every run not yet uploaded, the pilot included.
      - Two ward tiles reach into the reserve as OSM draws it (relation
        7596930), because the City's ward lines and OSM's reserve boundary
        disagree: `westfort-nw-sw-nw` by 0.35 km² (7%) and `westfort-ne-se`
        by 0.07 km². Checked 2026-12-01 against snapshot 71: no address in
        either tile is on reserve land (nearest, 1055 Chippewa Rd, is 105 m
        off it), and no `THUNDER BAY` row anywhere is. Only FWFN rows are,
        and ingest drops those. No fix needed; recheck only if a later feed
        puts a City address on reserve land.
      - **McKellar runs made 2026-12-17: runs 125–143**, every McKellar tile
        but the pilot's. OSM extract of 2026-12-16 (all 494 pilot nodes are in
        it, unchanged), source snapshot 71. 7,758 candidates: 46 MATCH, 4
        MATCH_FAR, 7,708 MISSING; 129 open for review (123 of them spot
        checks). No address is in two of these runs or in the pilot. Same
        result as 11-08 plus one new address, 125 North St. Runs 80–99 are
        superseded: **don't review or upload them** (83 is the pilot's tile).
        `tool.db` backed up to `data/thunder-bay/pre-mckellar-2026-12-17/`.
      - **Street names to settle before uploading** (2026-12-17). 233 McKellar
        addresses, 230 of them auto-approved, are on 20 streets with no OSM
        road of that name. `onboarding/street_name_check.py` lists them; run
        it for every ward.
        - Same name, written differently (132): First, Second, Third, Fourth,
          Fifth, Sixth and Seventh Avenue (OSM `1st Avenue` ...),
          `Lincoln (f.w.)` and `Lincoln (p.a.) Street`, `Macdonell Street`
          (OSM `MacDonell Street`). **Done 2026-12-17**: OSM's spelling, as
          10 `[streets.overrides]` in `config.toml`, applied to the 133 rows
          in runs 125–143 (verdicts unchanged; backup in
          `data/thunder-bay/pre-overrides-2026-12-17/`). The City's spelling of
          the numbered avenues goes onto the roads as `alt_name`, by hand,
          before run 136 is uploaded: [docs/alt-name-step.md](docs/alt-name-step.md).
          - [x] alt_name changeset uploaded 2026-12-18 00:03 UTC from `skfd`:
            [changeset 193442435](https://www.openstreetmap.org/changeset/193442435),
            13 ways, `alt_name` added and nothing else changed (checked
            against each way's previous version). Run 136 can go up.
        - City and OSM disagree (67): Pacific Avenue (45; OSM splits it into
          East and West, so one override can't fix it), Mooney Avenue (13; OSM
          `Mooney Street`), Waverly Street (9; OSM `Waverley Street`).
          **Decided 2026-12-18**: the street signs say Waverley Street and
          Mooney Street, so both are overrides, applied to the 22 rows in runs
          133, 141 and 143 (verdicts unchanged; backup in
          `data/thunder-bay/pre-overrides-2026-12-18/`). Pacific Avenue and
          Balmoral Street keep the City's plain name, even beside OSM's
          East/West and North/South sections.
        - Roads missing from OSM: to be mapped from imagery before their
          addresses go up. The City's street network
          (`Street_Network_Feature_Layer`, same ArcGIS org, same Open Data
          Licence) has Oasis Lane, Vista Lane and Moss Street, but no Kam
          Street, Langworthy Avenue, 9th Avenue or 15th Avenue at those spots:
          those 9 addresses are probably City errors, to reject at review.
          Oasis Lane and most of Vista Lane: mapped from imagery 2026-12-18 in
          [changeset 193448247](https://www.openstreetmap.org/changeset/193448247).
          `name=Vista Lane` on the Beverly Street stretch (way 1595454069):
          [changeset 193448479](https://www.openstreetmap.org/changeset/193448479).
          Moss Street, new from Park Avenue on the City's line:
          [changeset 193448459](https://www.openstreetmap.org/changeset/193448459).
          Both checked 2026-12-18: exactly the prepared edits. The 25
          addresses on these three roads now have their road; the 9 others
          (Kam Street 6, Langworthy Avenue, 9th and 15th Avenue) are approved
          automatically and must be rejected at review.
        - No such road in OSM (34): Oasis Lane 20, Kam Street 6, Vista Lane 4,
          and one each on Moss Street, Langworthy Avenue, 9th and 15th Avenue.
        - 71 more are over 150 m from the OSM road of their own name. Most
          notable: 209 McVicar St, 6.7 km from McVicar Street and next to 210
          Ross St, so probably a City error; and Balmoral St, which OSM splits
          into plain, North and South. **Five uploaded pilot addresses are on
          it** (400, 430, 470, 600, 640 Balmoral Street); beside 430 and 640
          the OSM road is `Balmoral Street South`.
        - Runs 125, 128, 137, 138, 139 and 142 have neither problem.
        - Outside McKellar the 11-08 runs show about 105 more such names,
          e.g. `St. Paul Street` (OSM `St Paul Street`) and `15th Side Road`
          (OSM `15th Sideroad`).
      - **Any tile, in any order (decided 2026-12-18)**, as in Toronto, not ward
        by ward. Every other tile got a new run on 2026-12-18: **runs
        144–236**, the 93 non-McKellar tiles, source snapshot 71, OSM extract
        of 2026-12-16. 36,529 candidates: the 11-08 runs plus the City's
        changes up to 11-30 (71 new addresses, 10 gone; Erindale Crescent
        became Erindale Street), with verdicts otherwise identical. **Runs 1–114
        are superseded: don't review or upload them.** The next/previous tile
        buttons pick a tile's newest run, and the tile page and the dashboard
        list newest first, but the old runs are still there and still
        uploadable: open only 125–143 and 144–236. Backup
        in `data/thunder-bay/pre-citywide-2026-12-18/`.
        - Before building, 8 more spelling overrides (the four `Side Road`s,
          `Cadillac Circ`, `R.S. Piper`, `Lar-Den`, `Macdougall`), so they are
          in runs 144–236 from the start.
        - `John St. Road` (227) and the six `St.` names (`St. Paul Street`
          and others, 82) can't be overrides: the engine refuses an entry that
          normalizes the same, yet the upload would write `St. Paul Street`
          beside OSM's `St Paul Street`. Needs an engine change.
        - Street check over runs 144–236:
          [docs/street-check-citywide.md](docs/street-check-citywide.md).
          1,681 addresses on 100 names have no OSM road of that name (1,643
          auto-approved). 34 runs have none, and 24 of those have nothing over
          150 m from its road either. `Greengate Circ` (33) and `Meadpw Place`
          (8, a City typo, no OSM road yet) would also upload wrong: hold
          runs 184–187.
        - `St.` and `John St. Road`: **done 2026-12-18**. Engine `e86ed1d7`
          accepts an override that changes only punctuation; the 7 overrides
          were applied to the 309 addresses in runs 165, 167–169, 171, 205,
          223, 224, 228 and 230 by rewriting `street_raw` alone (same
          `street_norm`, so verdicts and reviews are untouched; backup in
          `data/thunder-bay/pre-st-spelling-2026-12-18/`). Those runs are no
          longer held for this.
        - OSM typos, the City is right: `Riverveiw Drive West` (90 addresses),
          `Longbow Cresent` (31), `Foothil Drive` (26). Rename prepared
          2026-12-18 as `data/thunder-bay/josm/street-typos-2026-12-18.osm`
          (6 roads, plus `addr:street` on the 14 CanVec endpoints and 1
          building that carry the Riverveiw typo), to open in JOSM and upload
          from `skfd`. **Uploaded 2026-12-18, changeset 193489567**: 21
          changes, comment and source as prepared, every object checked on the
          API.
        - Directions the City has and OSM's roads don't (Empire Avenue East
          170, Redwood Avenue West 182, Parkway Drive West 65, Tarbutt Street
          South 46): the CanVec range endpoints follow OSM's roads (Empire
          Avenue 58, Redwood Avenue 48 and 4 `West`, Parkway Drive 13, Tarbutt
          Street 26). **OSM's plain name, decided 2026-12-18.** Four overrides,
          applied to the 463 addresses in runs 147, 152, 154, 155, 157, 160,
          212, 214, 215, 218, 219, 220 and 222 with the engine's re-conflate
          recipe (backup in `data/thunder-bay/pre-directions-2026-12-18/`).
          Verdicts: 461 still missing, 2 now match an OSM address; review
          unchanged (the same 15 spot checks, no decisions lost). The other
          halves keep their direction: `Empire Avenue West` (3, on an unnamed
          way; 234 exists on both halves) and `Redwood Avenue East` (OSM has
          that road). `Tarbutt Street North` (1 address, run 222) was not
          decided. The 5 CanVec endpoints tagged `Redwood Avenue West` carry
          2609–2833, the City's Redwood Avenue East numbers: a CanVec error,
          not fixed.
        - Ready after the direction fix (names all in OSM, nothing over 150
          m): add runs 155, 157, 214, 215, 219, 220 to the 30, and 212 once
          the typo rename is uploaded. Names now fine but some far addresses:
          152, 154, 160. Still held for other names: 147 (Burr Street), 218
          (Ryerson Place), 222 (Tarbutt Street North).
        - Held tiles worked through 2026-12-18/19
          ([docs/held-tiles.md](docs/held-tiles.md)): 183 addresses on unbuilt
          streets rejected; 35 JOSM changesets uploaded by the mapper and
          checked (19 roads drawn or named from the City's network, 16 names
          set to the City's after
          [docs/street-name-clashes.md](docs/street-name-clashes.md)).
          Tarbutt Street North became plain Tarbutt Street. Now 47 runs ready,
          38 with only far addresses to look at, 8 McKellar runs with known
          decisions, 19 still held.
        - Proposed roads (2026-12-19): no building on the imagery for most of
          the 69 addresses on Colville, Southcliff, Arnold and Heathcliff's
          extension, but the mapper decided to import them and drew the roads
          as `highway=proposed` (changesets 193490808, 193490832, 193490846,
          checked). Run 180 joins the far list: 47 ready, 39 far-only, 8
          McKellar, 18 held.
        - Sign checks and single cases (2026-12-19,
          [docs/sign-checks.md](docs/sign-checks.md),
          [docs/single-cases.md](docs/single-cases.md)): overrides for Twin City
          Crossroads, Shipyard Road, Blaquier Street, Greengate Circle and
          Meadow Place. The mapper fixed Fieldstone, Brannan, Fortuna, Greengate
          and Oak in OSM and uploaded Yonge Court and the St. Patrick's Square
          node. 13 addresses skipped with `skip-for-now` notes. No run held.
        - Split streets (2026-12-19, [docs/forum-directions.md](docs/forum-directions.md)):
          both halves carry the direction or neither. This replaces the 12-18
          plain names for Empire Avenue East and Redwood Avenue West (Parkway
          and Tarbutt stay plain): 352 addresses re-matched, 8 rejected as
          already in OSM (two schools, six Empire building nodes). **Runs 154,
          155, 157, 160, 214, 215, 218, 219, 220 and 222 wait for the direction
          changesets** (one per street, Balmoral included since its signs all
          say plain: 70 road renames, 158 `addr:street` changes, in
          `data/thunder-bay/josm/directions-2026-12-19/`). **Uploaded 2026-12-19**
          (Balmoral 193493272, Atlantic 193493283, Riverview 193493301, Lillie 193493307, Ford 193493349, Redwood 193493371, Empire 193493381); checked on the API, no run held. Backup: `data/thunder-bay/pre-empire-redwood-2026-12-19.db`.
        - OSM since the 12-16 extract, whole city bbox (checked 2026-12-18): 7
          changesets, no address edited in Thunder Bay. Only `skfd`'s four
          street edits, and three `#mapyourgrid` changesets whose address
          edits are in Burnaby, Ottawa and Sudbury.
- [ ] **20.** Publish a DB snapshot after the pilot (`/publish-db ../thunder-bay-address-import`)
      and after each ward. After the pilot: done 2026-12-01,
      [`tool-db-20261201`](https://github.com/skfd/thunder-bay-address-import/releases/tag/tool-db-20261201)
      (9 MB, kv empty, no secret from `.env.prod` or `osm_auth.json` in it).
- [ ] **21.** Watch the forum thread and the account history; answer within a
      day.

## Phase 6 — Fort William First Nation: dropped

Decided 2026-11-30: Fort William First Nation's 378 addresses are not
imported. It is our decision, not the Nation's (README, Decisions). The engine
leaves their rows out at ingest (`[municipality] exclude`, step 19), so the 9
`fort-william-first-nation-*` tiles only ever make empty runs.

## Phase 7 — Close and maintain

- [ ] **24.** Closing report on the wiki page and the forum thread.
- [ ] **25.** Add `[maintenance] since = "<date>"` to `config.toml` and copy the
      engine's `scripts/maintenance-reminder.caller.yml` to
      `.github/workflows/maintenance-reminder.yml`. From then on, a reminder
      issue arrives on the 1st of each month.
