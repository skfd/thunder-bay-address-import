# Which tiles are held, and what frees each (2026-12-19)

From `onboarding/street_name_check.py 125 236`, run 2026-12-19 against the city
clip of the 2026-12-16 extract with the mapper's 45 changesets since then
applied (Geofabrik's file doesn't have them yet). Rejected addresses don't
count. Runs 1–114 are superseded and not listed.

All 35 JOSM layers of 2026-12-18/19 are in OSM, checked object by object on
the API: changesets 193489819–193490092 (roads) and 193490190–193490495
(names). 988 addresses on names with no OSM road went down to 244.

## Ready: 47 runs

No street name without an OSM road, and nothing over 150 m from its road:
125 126 128 137 138 139 142 143 145 150 151 153 155 157 158 159 162 163 170 172
173 178 179 193 196 198 200 201 203 206 207 208 209 210 212 214 215 216 217 218
219 220 223 224 229 230 235.

In run 212, reject 675 Riverview Drive West at review: it is in review because
the building beside it said `Riverveiw`, and since changeset 193489567 that
building carries the address.

## Names fine, some addresses far: 39 runs

Look at the addresses over 150 m from their road at review: 127 136 140 144
146 147 148 152 154 160 161 164 166 167 168 169 171 174 175 176 177 180 181 183 188
190 191 192 194 197 199 211 213 221 222 225 228 231 233.

## McKellar: decided already

- 129, 130 and 133 only have `Pacific Avenue`, where the City's name was kept
  (2026-12-17).
- 131, 132, 134, 135 and 141 only have the 12 known rejects (9th Avenue, 15th
  Avenue, Kam Street, Langworthy Avenue; see the checklist).
- Rejected in the database 2026-12-19, so none can upload by accident: Kam
  Street 6, Langworthy Avenue 160, 15th Avenue 541, 9th Avenue 561. Also 675
  Riverview Drive West (run 212) and 2818 Redwood Avenue East (run 217, already
  in OSM as CanVec node 888989016 once its street was corrected).

## Proposed roads: import (decided 2026-12-19)

Colville Avenue (16, runs 180, 182), Southcliff Avenue (15, run 186), Arnold
Avenue (2, run 182) and Heathcliff Drive past OSM's 40 m stub (36, run 186)
are lots on old registered plans: their City record numbers sit among
Hawkridge Drive's and Edith Avenue's, not with new streets like Aquamarine
Drive (72k+). Bing, Esri, Esri Clarity and Mapbox show an empty field at
Heathcliff/Southcliff and forest at Colville and Arnold. The exceptions are
188 Arnold, a house (way 372894599, no address in OSM); 376 Colville, an
outbuilding; and 370 Colville, trailers. Annotated screenshots are in
`data/thunder-bay/imagery-2026-12-19/`.

The mapper decided to import the addresses anyway and to map the roads as
`highway=proposed` + `proposed=residential` from the City's line, which
`build_roads.py --proposed` writes to `data/thunder-bay/josm/proposed-2026-12-19/`
(3 files). Colville's addresses east of Belton Street (146–271) have no City
line, so no road is drawn there. Uploaded 2026-12-19 and checked on the API:
changesets 193490808 (Heathcliff/Southcliff), 193490832 (Colville), 193490846
(Arnold). Run 180 moved to the far list above.
Runs 182 and 186 still wait on Kingsley (p.a.) and Greengate.

## Sign checks done (2026-12-19)

The mapper checked the disputed names:

- **OSM's name is right, so the City's name is overridden in `config.toml`:**
  Twin City Crossroads (165), Shipyard Road (234), Blaquier Street (226, 227).
  The 59 addresses were re-matched (backup `data/thunder-bay/pre-signs-2026-12-19.db`).
- **The City's name is right; the mapper fixed OSM by hand:**
  - Fieldstone Place (195).
  - Brannan Lane (184, 186).
  - Fortuna Drive (189), split from Baccus Drive.
  - Oak Place (202), newly drawn.
  - Greengate Circle (184–186), with the override `GREENGATE CIRC = Greengate
    Circle`. The loop w75169137 and the north leg w75170466 were renamed later
    the same day (checked on the API).
- **Yonge Court (149, 156):** the T arms are now unnamed `parking_aisle`s. The
  mapper chose to split Yonge Street at Christina Street West and call the north
  72 m Yonge Court, as the City draws it: `data/thunder-bay/josm/yonge-2026-12-19/`.
  The 24 addresses sit along the T arms, 100 m either side of that stub.
- **St. Patrick's Square (204):** no sign seen. The City skips Red River Road
  numbers 421–487 and gives exactly that range to the Square: both sides of
  Red River Road from High Street to Waverly, plus New Street's north end.
  The unnamed lane w75170809 south of Red River Road follows the City's line.
  Picture: `data/thunder-bay/imagery-2026-12-19/st-patricks-square.png`.
  Decided by the mapper the same day: import with the City's name (exported as
  `St. Patrick's Square`) and add a `place=square` node of that name in the
  strip between the two City lines (`data/thunder-bay/josm/st-patricks-2026-12-19/`).
  Run 204 is freed.

Freed: 165, 184, 185, 186, 189, 202, 226, 227, 234. Look at the far addresses
at review, because the matching extract predates the mapper's renames.

## Single cases decided (2026-12-19)

See [single-cases.md](single-cases.md): Meadow Place (187) and Highway 11-17
(236) are imported; St. John Street (205) too. Kingsley (P.A.) Avenue (182, 232),
Burwood Drive 315 and 9th Avenue 852 (195) are skipped with `skip-for-now`
notes. Freed: 182, 187, 195, 205, 232, 236.

## Still held: none

Yonge Court is in OSM (w1595696547, changeset 193491930) and so is the St.
Patrick's Square node (n14503245210, changeset 193492070), both checked on the
API on 2026-12-19. Every run 125–236 can be imported.

## Split streets: both halves or neither (2026-12-19)

The mapper's rule: a street split in two carries the direction on both halves
or on neither. The `EMPIRE AVE E` and `REDWOOD AVE W` overrides are gone, so
352 addresses re-matched as Empire Avenue East and Redwood Avenue West. 315
Empire (Kingsway Park school) and 600 Redwood (St. Francis school) are already
in OSM and were rejected. **Runs 154, 155, 157, 160, 214, 215, 218, 219, 220
and 222 wait for the direction changeset**
(`data/thunder-bay/josm/directions-2026-12-19/`, one file per street: Empire,
Redwood, Ford, Lillie, Riverview, Atlantic and Balmoral; 70 road renames and 158
`addr:street` changes). Balmoral goes plain, as the City names it.

**Uploaded 2026-12-19** (Balmoral 193493272, Atlantic 193493283, Riverview 193493301, Lillie 193493307, Ford 193493349, Redwood 193493371, Empire 193493381), every object checked on the API, and a live
scan along each street found no plain or mixed name left. The ten runs are free
again: nothing is held.

## History: the 42 runs held on 2026-12-18

**Decided 2026-12-18:** groups 1–2 get one JOSM changeset per street, which the
mapper reviews against imagery and uploads. Group 3's addresses stay out
(rejected). Group 4 is investigated first, then the mapper checks the signs.

- Groups 1–2: 19 files in `data/thunder-bay/josm/roads-2026-12-18/`, loaded
  into JOSM as one layer each. The Rockcliff subdivision is one file (with
  Rock Point Drive, which no address uses yet), so its junctions connect. Only
  segments the City marks as built are drawn. **Colville Avenue (16
  addresses) and Southcliff Avenue (15) are entirely `PROPOSED LOCAL ROAD`,
  so nothing was drawn**, and so are parts of Mount Vista, Ouimet, Rockcliff
  and Topaz. The way named Gabriella Court is split where the City's court
  ends. Kingsley Avenue (348 m) and 110th Avenue (339 m) serve one address
  each, in the area of the unbuilt streets below; check them on imagery
  first. No OSM way is changed by more than one file.
- Group 3: 183 addresses rejected (`review.resolve`, with the decision as the
  note; backup in `data/thunder-bay/pre-unbuilt-2026-12-18/`). Runs 161 (100),
  178, 180, 181, 182 (24), 192, 194, 195, 228, 231, 232 (18), 236. This frees
  178 (now clean) and 181, 228 and 231 (only far addresses left).

- Group 4, investigated in [street-name-clashes.md](street-name-clashes.md).
  **Decided 2026-12-19:** the confident verdicts become 16 JOSM files in
  `data/thunder-bay/josm/clash-2026-12-19/`, loaded as one layer each. These
  rename OSM's road to the City's name: Granite Road, Edith Avenue, Grand
  Point Road, Whiskeyjack Crescent, Tuscany Court, Silverstone Court, Raccoon
  Square, Mount McRae Court and Crescent, Huntsmen Court, John Paterson Drive,
  Southcliff Place. These split a road and name the City's piece: Fireweed
  Court, Ruby Court, Lexington Crescent, South Creek Square. Aquamarine Court
  is a new 27 m spur.
  - A CanVec address node moves to the new name only if the City has that number
    on the new street. A CanVec range moves whole, and only when its line runs
    along the renamed road and one of its end numbers is a City address there.
  - Left as they are: ranges 384–384 Sandy Beach Road (Grand Point), 300–300
    Sandy Beach Road (Whiskeyjack) and two `401 John Patterson Drive` nodes,
    none of which is a City address. The last will point at a road name that no
    longer exists.
  - No object is changed by two files, across both folders.
  - `TARBUTT ST N` became `Tarbutt Street` too (run 222).
  - Still waiting on the mapper's sign checks: Twin City Crossroad(s), St.
    Patrick's Square, Fieldstone Place, Shipyard, Blaquier, Brannan, Fortuna
    Drive, Yonge Court's arms, Greengate, Oak Place.

What frees them, from least to most judgement needed:

1. **Name an unnamed OSM way** (7 names). The City's line runs along a way with
   no name. Bishop Court (167, 170), Deer Court (194), Derek Burney Drive and
   Place (191, 192), Empire Avenue West (156), Gabriella Court (196), Ryerson
   Place (218).
2. **Draw a missing road from the City's street network** (14 names): Bowman,
   Machray and Pennington Avenue (144, 148), Burr Street (146, 147), Colville
   Avenue (180, 182), Kingsley Avenue (161), Mount Vista Drive, Ouimet Drive,
   Rockcliff Crescent and Drive and Southcliff Avenue (186), Renfrew Road (174),
   Sparrow Drive (188), Wilen Road (183). **Extend a partly mapped road** (3):
   Point Place and 110th Avenue (161), Topaz Crescent (177).
3. **Probably unbuilt streets** (25 names, about 175 addresses). There is
   no road of the name in either the City's street network or OSM. About half
   of these addresses are `City Owned` (3% citywide), which suggests lots on
   unopened road allowances: 107th–115th Street, Horace, Roy and Terence Street
   (161), Antonia, Brighton, Cecil, Jackson, Penrose and Sterling (180–182),
   Toronto Street (194), Kitchener and Scott Street (192), 14th Avenue (195),
   Frederick, Granby, Nipissing and Ottawa Avenue, Strathy (228–236), Parsonage
   (178). Separate cases: `Highway 11-17` (5, run 236, OSM uses another
   name), `Burwood Drive` (1; the City network and OSM have Burwood Road),
   `Kingsley (p.a.) Avenue` (10), `St. John Street` (2, run 205), and `Meadpw
   Place` (8, run 187; a City typo for Meadow Place).
4. **OSM has the road under another name** (the City's line runs along it):
   - Spelling or suffix, which the signs settle: Mount McRae / McCrae Court
     and Crescent (28, 187), Huntsmen / Huntsman Court (8, 168), John Paterson
     / Patterson Drive (3, 191), Brannan / Brannon Lane (5, 184, 186), Twin
     City Crossroad / Crossroads (10, 165), Blaquier Avenue / Street (8, 226,
     227), Shipyard Drive / Road (8, 234), Greengate Circ / Greengate
     Crescent or Green Gate Circle (33, 184–186), Tarbutt Street North (1,
     222).
   - Court or Place beside the main road's name: OSM may lack the spur or
     run the main road's way over it. Fireweed Court (16, 167, 168), Ruby,
     Silverstone and Aquamarine Court (21, 177), Tuscany Court (14, 180),
     Fieldstone Place and South Creek Square (21, 195), Yonge Court (24, 149,
     156), Oak Place (6, 202), Southcliff Place (7, 186), Raccoon Square (5,
     194).
   - A different name altogether: Granite Road on OSM's Paquette Road (50,
     165, 167, 175), Grand Point Road and Whiskeyjack Crescent on Sandy Beach
     Road (29, 161), Lexington Crescent on Summerhill Drive (27, 195), Edith
     Avenue on Arnold Avenue (12, 182), Fortuna Drive on Baccus Drive (6, 189),
     St. Patrick's Square on Red River Road (18, 204).
