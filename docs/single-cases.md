# The six single cases still holding runs (2026-12-19)

Each picture shows the City's addresses as yellow dots on iD's Bing imagery. They
are in `data/thunder-bay/imagery-2026-12-19/` (gitignored). The OSM link puts a
marker on the spot. "New in Nov" means the address first appeared in the City
feed of 2026-11-25 (snapshot 71); every other address has been there since the
tracker started in June.

| # | Case (runs) | Addresses | On the ground | City data | Options (my lean first) | Links |
|---|---|---|---|---|---|---|
| 1 | **Meadpw Place** (187) | 8: 1025–1055 odd, 1030–1050 even, 1065; all regular property | A cleared strip with a gravel track running west off 15th Side Road, south of Highway 61, between two rows of lots. A new cul-de-sac being built; no houses on the lots yet | **New in Nov**, with no record number and no street line. No Meadow-anything street exists in the City data, so "Meadpw" looks like a typo for Meadow Place | **Wait for the next City feed** (a new street's typo usually gets fixed) · import as Meadow Place (a guess) · import as Meadpw Place | [OSM](https://www.openstreetmap.org/?mlat=48.33171&mlon=-89.33545#map=18/48.33171/-89.33545) · `single-1-meadpw.png` |
| 2 | **Kingsley (P.A.) Avenue** (182, 232) | 10: 130, 131, 151, 161, 168, 171, 181 east of Balsam St; 820, 821, 836 by the Expressway. 8 City-owned | Forest throughout, a paper road allowance in the same grid as Colville and Arnold. "P.A." means Port Arthur: the City adds it to tell this apart from Kingsley Ave in Fort William (460, drawn on 2026-12-18) | Old records (12478–13704), no street line at all | **Leave out**, like the 2026-12-18 unbuilt streets: no City line, nearly all City land · import as "Kingsley Avenue", giving two Kingsley Avenues in one city | [OSM west](https://www.openstreetmap.org/?mlat=48.46663&mlon=-89.22350#map=18/48.46663/-89.22350) · [OSM east](https://www.openstreetmap.org/?mlat=48.46700&mlon=-89.21140#map=18/48.46700/-89.21140) · `single-2a-…`, `single-2b-…` |
| 3 | **Highway 11-17** (236) | 5: 1000 (the Terry Fox Monument lookout), 1001 and 801 south of the highway, 100 and 101 north. 3 City-owned | The monument loop and woods. OSM names the road Thunder Bay Expressway here and Terry Fox Courage Highway to the east | Old records (15481–15506). "Highway 11-17" is how the monument's address is commonly written | **Import as "Highway 11-17"**: the City name and real usage, though no OSM road carries it as `name` · override to Thunder Bay Expressway · leave out all but 1000 | [OSM](https://www.openstreetmap.org/?mlat=48.48600&mlon=-89.16180#map=16/48.48600/-89.16180) · `single-3-highway-11-17.png` |
| 4 | **St. John Street** (205) | 2: 317 (regular), 323 (City-owned) | Both inside the open green lot between Van Norman Street and Algoma Street North. No street there | Old records (6910–6911), no street line | **Leave out**: no street on the ground or in the City network, so it's probably a closed street or a lot name · import anyway | [OSM](https://www.openstreetmap.org/?mlat=48.43877&mlon=-89.22350#map=19/48.43877/-89.22350) · `single-4-st-john.png` |
| 5 | **Burwood Drive** (195) | 1: 315, "Address Only" | In forest north of Oliver Road. Burwood **Road** (101–298) ends at Oliver Road from the south | **New in Nov** (record 76853, among the newest) | **Wait for the next City feed**: probably a typo for Burwood Road, or a brand-new street · override to Burwood Road | [OSM](https://www.openstreetmap.org/?mlat=48.42046&mlon=-89.28138#map=18/48.42046/-89.28138) · `single-5-burwood.png` |
| 6 | **9th Avenue** (195; 561 in run 131 is already a known reject) | 1 here: 852, City-owned | At the woods' edge beside the small 8th/10th Avenue cluster, by a vacant field. There is no 9th Avenue anywhere | Old records, no street line | **Leave out**, matching 561 · import anyway | [OSM](https://www.openstreetmap.org/?mlat=48.41279&mlon=-89.26386#map=18/48.41279/-89.26386) · `single-6-9th-avenue.png` |

## Decided by the mapper (2026-12-19)

1. Meadpw Place: import as **Meadow Place** (override in `config.toml`), with
   no road drawn for now.
2. Kingsley (P.A.) Avenue: skipped for now.
3. Highway 11-17: imported as is (`Highway 11-17`).
4. St. John Street: imported as is (`St. John Street`).
5. Burwood Drive 315: skipped for now.
6. 9th Avenue 852: skipped for now (and 561 in run 131 with it).

## How a skip is tracked

A skip is a rejection of the candidate inside its run: `review.resolve(...,
"REJECTED", note=...)`. It writes a `review_items` row (status `REJECTED`, the
note) and a `REVIEW_REJECTED` audit event. Nothing else remembers it. The
monthly maintenance only takes addresses that are **new** to the City feed (by
first appearance, so an attribute edit doesn't count), so a skipped address
the City leaves alone never comes back by itself. To find them again, every
skip carries a note that starts with `skip-for-now`:

```sql
SELECT r.run_id, c.housenumber, c.street_raw, r.note
FROM review_items r JOIN candidates c USING (run_id, candidate_id)
WHERE r.status = 'REJECTED' AND r.note LIKE 'skip-for-now%';
```

To bring one back, reopen it (`review.resolve(run, cid, "OPEN")`) in a run
that isn't uploaded yet, or add it to a later run by hand.
