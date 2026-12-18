# alt_name on the numbered avenues: a manual step before upload

Decided 2026-12-17: where the City and OSM spell a street differently, the
import writes **OSM's** spelling, and the City's spelling goes onto the road
as `alt_name`. The first is automatic (`[streets.overrides]` in
`config.toml`). This page covers the second, which you do by hand.

## Which roads

In McKellar, only the seven numbered avenues near Port Arthur's downtown. The
City writes `FIRST AVE`; OSM has `1st Avenue`. Lincoln and MacDonell get
overrides but no `alt_name` (see "What doesn't get an alt_name").

| Road (`name`) | add `alt_name` | ways (OSM extract of 2026-12-16) |
|---|---|---|
| 1st Avenue | First Avenue | 75151079, 75151423, 75158742, 75166085 |
| 2nd Avenue | Second Avenue | 75157447, 75161309 |
| 3rd Avenue | Third Avenue | 75158965 |
| 4th Avenue | Fourth Avenue | 75163680 |
| 5th Avenue | Fifth Avenue | 75168755 |
| 6th Avenue | Sixth Avenue | 75157583, 75161783, 75164690 |
| 7th Avenue | Seventh Avenue | 75154909 |

That's 13 ways, all CanVec residential roads. None has an `alt_name`,
`old_name` or `official_name` yet, and no other road in Thunder Bay has these
names.

## How (JOSM)

1. Log in to JOSM as **`skfd`**, not `skfd imports`. This is a hand edit to
   roads, the same as the 534 McKellar fix before the pilot.
2. Download the area rather than the way ids, so that a way split since
   12-16 isn't missed: *File → Download data*, bounding box
   `48.412, -89.246` to `48.422, -89.229`.
3. For each avenue: *Edit → Search* (Ctrl+F), `name="1st Avenue"`, select.
   Check that the count matches the table. If it's higher, a way was split:
   that's fine, tag them all. Then add `alt_name=First Avenue` in the
   tags panel. With several ways selected, the tag goes on all of them.
4. *Validate*, then upload as one changeset:
   - `comment=Add the City of Thunder Bay's spelling of the numbered avenues as alt_name (First Avenue on 1st Avenue ...), ahead of the address import`
   - `source=City of Thunder Bay Open Data`
   - no `import=yes`: it adds no data beyond the names.
5. Write the changeset number into `IMPORT_CHECKLIST.md` step 19.

In iD it works the same way: shift-click the ways of one avenue, then add the
tag in the multi-selection editor. The JOSM search makes it harder to miss a
way.

**Done 2026-12-18**: [changeset 193442435](https://www.openstreetmap.org/changeset/193442435)
from `skfd`, 13 ways.

## What waits for it

Only **run 136** (`mckellar-nw-se`). It holds 109 of the 112 numbered-avenue
addresses. Upload it after the alt_name changeset, so the City's spelling is
on the road before addresses that use OSM's spelling arrive.

The other three numbered-avenue addresses are in run 141: 300 4th Avenue, and
297 and 298 7th Avenue. They are City-owned parcels about 415 m east of where
OSM's avenues end, on the line of the avenues extended, with no road there.
Look at them in review and probably reject them.

## What doesn't get an alt_name

`alt_name` is for another name people actually use, not for another way of
writing the same one. Leave these out:

- **Disambiguators**: `LINCOLN (P.A.) ST` / `LINCOLN (F.W.) ST`. The City uses
  the former town to tell its two Lincoln Streets apart.
- **Case**: `MACDONELL ST` → `MacDonell Street`.
- **Punctuation and abbreviation**: `St. Paul Street` against OSM's
  `St Paul Street`, or `15th Side Road` against `15th Sideroad`. There are
  many in other wards. An override is enough for these.

## For the next wards

Run `onboarding/street_name_check.py <first run> <last run>` on each ward's
fresh runs before reviewing them. For each street it lists:

1. Decide: OSM spelling (an override), or a real disagreement to look at on
   the ground or ask about.
2. For an override, add the entry to `config.toml` `[streets.overrides]` and
   apply it to the existing runs (engine `docs/knowledge/street-overrides.md`,
   "Applying a new override to runs that already exist").
3. If the City's form is a different name rather than a different way of
   writing it, add it here and do the alt_name changeset before that tile is
   uploaded.
