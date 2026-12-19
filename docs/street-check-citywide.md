# Street names outside McKellar (2026-12-18)

Runs 144-236 are the 93 non-McKellar tiles, made 2026-12-18 from source
snapshot 71 and the 2026-12-16 OSM extract, with every `[streets.overrides]`
entry as of that day. Produced by `onboarding/street_name_check.py 144 236` and
a one-off classifier that also reads the City's street network
(`Street_Network_Feature_Layer`). Both are read-only.

1,681 addresses on 100 street names have no OSM road of that name; 1,643 of
them are approved without review, so review alone won't catch them.

**Since 2026-12-18 (later the same day):** `Empire Avenue East`, `Redwood Avenue
West`, `Parkway Drive West` and `Tarbutt Street South` are overrides to OSM's
plain name (463 addresses re-matched); the per-run table below no longer lists
them.

**Since 2026-12-19:** Empire Avenue East and Redwood Avenue West are back to the
City's names (both halves of a split street carry the direction, or neither);
OSM's plain halves get renamed in the direction changeset. Parkway Drive and
Tarbutt Street stay plain. See [forum-directions.md](forum-directions.md).

## What OSM has along the City's line for each name

- **OSM_OTHER_NAME**: OSM has a road there under another name. Either a
  spelling disagreement (signs decide), a direction the other side lacks, or a
  short court or place off a road that OSM doesn't draw separately.
- **NAME_UNNAMED_WAY**: OSM has the road, unnamed. Add the name (like Vista Lane).
- **PARTLY_MAPPED / DRAW_ROAD**: the road is partly or entirely missing (like Moss
  Street).
- **NOT_IN_CITY_NET**: the City's own street network has no street of that name
  near its addresses. The cause is not known yet, so don't reject them on
  this alone. For example, the 107th-115th Street cluster (run 161, 80
  addresses) lies along the City's 108th Avenue. One is a plain typo:
  `Meadpw Place` (8, new in the feed) is Meadow Place, and OSM has no road
  there yet either.

The percentages are the share of the City's line within 12 m of each OSM way.

```
== OSM_OTHER_NAME: 42 names, 1279 addresses
  Aquamarine Court: 7  | Aquamarine Drive 50%; (nothing) 50% | runs 177
  Blaquier Avenue: 8  | Blaquier Street 90%; Matthews Street 10% | runs 226,227
  Brannan Lane: 5  | Brannon Lane 85%; Deepwood Drive 12%; 20th Sideroad 4% | runs 184,186
  Edith Avenue: 12  | Arnold Avenue 92%; Balsam Street 8% | runs 182
  Empire Avenue East: 170  | Empire Avenue 90%; Kingsway 1%; (unnamed service w1084026167) 1% | runs 154,155,157,160 — override to OSM's plain name 2026-12-18
  Fieldstone Place: 12  | Fieldstone Street 83%; South Creek Street 17% | runs 195
  Fireweed Court: 16  | Fireweed Bay 88%; Sunflower Street 12% | runs 167,168
  Foothill Drive: 26  | Foothil Drive 97%; Mountain Road 3% | runs 187
  Fortuna Drive: 6  | Baccus Drive 86%; Pomona Drive 14% | runs 189
  Grand Point Road: 11  | Sandy Beach Road 98%; (nothing) 2% | runs 161
  Granite Road: 50  | Paquette Road 99%; Community Hall Road 1% | runs 165,167,175
  Greengate Circ: 33  | Greengate Crescent 46%; Falconcrest Drive 33%; Green Gate Circle 20% | runs 184,185,186
  Huntsmen Court: 8  | Huntsman Court 75%; Saxon Drive 25% | runs 168
  John Paterson Drive: 3  | John Patterson Drive 95%; Hector Dougall Way 5% | runs 191
  John St. Road: 227  | John Street Road 94%; (nothing) 4%; Mapleward Road 0% | runs 165,167,168,169,171
  Lexington Crescent: 27  | Summerhill Drive 74%; Clearwater Way 26% | runs 195
  Longbow Crescent: 31  | Longbow Cresent 97%; Sunflower Street 3% | runs 167,168,170
  Mount McRae Court: 7  | Mount McCrae Court 100% | runs 187
  Mount McRae Crescent: 21  | Mount McCrae Crescent 96%; Mount McCrae Court 2%; Thunder Road 2% | runs 187
  Oak Place: 6  | Oak Avenue 50%; (nothing) 50% | runs 202
  Parkway Drive West: 65  | Parkway Drive 96%; James Street North 2%; Edward Street North 1% | runs 212,214,215 — override to OSM's plain name 2026-12-18
  Raccoon Square: 5  | Porcupine Boulevard 33%; Lynx Crescent 33%; (unnamed service w1097663691) 33% | runs 194
  Redwood Avenue West: 182  | Redwood Avenue 93%; Cambrian Crescent 1%; McMaster Street 1% | runs 214,215,218,219,220,222 — override to OSM's plain name 2026-12-18
  Riverview Drive West: 90  | Riverveiw Drive West 60%; Riverview Drive 32%; Edward Street North 3% | runs 212,213,216
  Ruby Court: 9  | Ruby Crescent 100% | runs 177
  Shipyard Drive: 8  | Shipyard Road 100% | runs 234
  Silverstone Court: 5  | Silverstone Place 67%; (unnamed service w1096751800) 33% | runs 177
  South Creek Square: 9  | South Creek Street 100% | runs 195
  Southcliff Place: 7  | Southridge Place 80%; Hawkridge Drive 20% | runs 186
  St. Clair Avenue: 25  | St Clair Avenue 96%; Shuniah Street 4% | runs 228,230
  St. George Avenue: 9  | St George Avenue 82%; Algoma Street North 9%; Jean Street 9% | runs 205
  St. James Street: 22  | St James Street 83%; Cumberland Street North 9%; Court Street North 4% | runs 223,224
  St. Joseph Street: 1  | St Joseph Street 100% | runs 205
  St. Patrick's Square: 18  | Red River Road 58%; New Street 23%; (nothing) 10% | runs 204
  St. Paul Street: 17  | St Paul Street 79%; Van Norman Street 11%; Camelot Street 5% | runs 223
  St. Vincent Avenue: 8  | St Vincent Avenue 88%; Algoma Street North 12% | runs 205
  Tarbutt Street North: 1  | Tarbutt Street 77%; (nothing) 9%; (unnamed service w1335736965) 5% | runs 222
  Tarbutt Street South: 46  | Tarbutt Street 86%; Frederica Street East 5%; Mary Street East 2% | runs 147,152,154,222 — override to OSM's plain name 2026-12-18
  Tuscany Court: 14  | Tuscany Drive 83%; (unnamed service w1096750342) 17% | runs 180
  Twin City Crossroad: 10  | Twin City Crossroads 99%; Hurtig Drive 1%; Oliver Road 0% | runs 165
  Whiskeyjack Crescent: 18  | Sandy Beach Road 99%; (unnamed residential w75166473) 1% | runs 161
  Yonge Court: 24  | Yonge Street 75%; Christina Street West 25% | runs 149,156

== NAME_UNNAMED_WAY: 7 names, 52 addresses
  Bishop Court: 15  | (unnamed residential w964172890) 88%; Pioneer Drive 12% | runs 167,170
  Deer Court: 13  | (unnamed residential w299141832) 92%; (unnamed service w1097366965) 8% | runs 194
  Derek Burney Drive: 7  | (unnamed service w481983871) 98%; Hawker Road 2% | runs 191,192
  Derek Burney Place: 2  | (unnamed service w1089435449) 67%; (unnamed service w1449257097) 20%; (unnamed service w481983871) 7% | runs 191
  Empire Avenue West: 3  | (unnamed service w75152675) 100% | runs 156
  Gabriella Court: 3  | (unnamed service w963076005) 100% | runs 196
  Ryerson Place: 9  | (unnamed residential w484917919) 100% | runs 218

== PARTLY_MAPPED: 3 names, 17 addresses
  110th Avenue: 1  | (nothing) 56%; 106th Street 31%; (unnamed service w1307612200) 13% | runs 161
  Point Place: 14  | (nothing) 53%; (unnamed residential w75166473) 47% | runs 161
  Topaz Crescent: 2  | (nothing) 50%; Dawson Crescent 46%; Aquamarine Drive 2% | runs 177

== DRAW_ROAD: 14 names, 123 addresses
  Bowman Avenue: 15  | (nothing) 75%; Rosslyn Road 25% | runs 144,148
  Burr Street: 3  | (nothing) 100% | runs 146,147
  Colville Avenue: 16  | (nothing) 92%; Onion Lake Road 8% | runs 180,182
  Kingsley Avenue: 1  | (nothing) 96%; Baffin Street 4% | runs 161
  Machray Avenue: 5  | (nothing) 91%; Rosslyn Road 9% | runs 144,148
  Mount Vista Drive: 2  | (nothing) 100% | runs 186
  Ouimet Drive: 3  | (nothing) 99%; Mount Forest Boulevard 1% | runs 186
  Pennington Avenue: 9  | (nothing) 75%; Rosslyn Road 25% | runs 144,148
  Renfrew Road: 1  | (nothing) 90%; County Boulevard 10% | runs 174
  Rockcliff Crescent: 6  | (nothing) 100% | runs 186
  Rockcliff Drive: 20  | (nothing) 100% | runs 186
  Southcliff Avenue: 15  | (nothing) 91%; Highway 61 5%; Hawkridge Drive 5% | runs 186
  Sparrow Drive: 25  | (nothing) 97%; Murphy Avenue 3% | runs 188
  Wilen Road: 2  | (nothing) 93%; Alice Avenue 7% | runs 183

== CITY_NET_FAR: 0 names, 0 addresses

== NOT_IN_CITY_NET: 34 names, 210 addresses
  107th Street: 10  |  | runs 161
  108th Street: 3  |  | runs 161
  109th Street: 5  |  | runs 161
  110th Street: 9  |  | runs 161
  111th Street: 8  |  | runs 161
  112th Street: 13  |  | runs 161
  113th Street: 10  |  | runs 161
  114th Street: 9  |  | runs 161
  115th Street: 3  |  | runs 161
  14th Avenue: 4  |  | runs 195
  9th Avenue: 1  |  | runs 195
  Antonia Street: 3  |  | runs 182
  Brighton Avenue: 4  |  | runs 182
  Burwood Drive: 1  |  | runs 195
  Cecil Avenue: 8  |  | runs 180,182
  Frederick Street: 3  |  | runs 232,236
  Granby Avenue: 6  |  | runs 228,232
  Highway 11-17: 5  |  | runs 236
  Horace Street: 8  |  | runs 161
  Jackson Street: 10  |  | runs 181,182
  Kingsley (p.a.) Avenue: 10  |  | runs 182,232
  Kitchener Street: 8  |  | runs 192
  Meadpw Place: 8  |  | runs 187
  Nipissing Avenue: 6  |  | runs 232
  Ottawa Avenue: 6  |  | runs 228,232
  Parsonage Street: 2  |  | runs 178
  Penrose Street: 1  |  | runs 182
  Roy Street: 13  |  | runs 161
  Scott Street: 1  |  | runs 192
  St. John Street: 2  |  | runs 205
  Sterling Avenue: 7  |  | runs 182
  Strathy Street: 1  |  | runs 231
  Terence Street: 9  |  | runs 161
  Toronto Street: 13  |  | runs 194
```

## Per run

Problem names are the ones above. Far is the number of addresses over 150 m
from the OSM road with their name (925 in all). The biggest groups are road
sections OSM doesn't have yet: Willard, Chilton and Sifton Avenue in the 4000s
are 1-1.8 km past where OSM's road ends. Next come names split by a direction:
the City's `Ford Street South` sits beside OSM's plain `Ford Street`. Rural
lots set back from the road are the smallest group.

**Hold** any run carrying `John St. Road`, a `St.` name, `Greengate Circ` or
`Meadpw Place`. Their addresses are approved, and would upload a spelling no
OSM road has.

| Run | Tile | Addresses | Review | Far | Street names with no OSM road |
|---|---|---|---|---|---|
| 144 | `westfort-nw-sw-nw` | 293 | 9 | 9 | Bowman Avenue, Machray Avenue, Pennington Avenue |
| 145 | `westfort-nw-sw-ne-nw` | 420 | 8 |  |  |
| 146 | `westfort-nw-sw-ne-ne` | 351 | 5 |  | Burr Street |
| 147 | `westfort-nw-se` | 420 | 7 | 18 | Burr Street |
| 148 | `westfort-nw-nw-sw` | 349 | 4 | 7 | Bowman Avenue, Machray Avenue, Pennington Avenue |
| 149 | `westfort-nw-nw-ne` | 341 | 5 | 5 | Yonge Court |
| 150 | `westfort-nw-ne-sw-sw` | 265 | 5 |  |  |
| 151 | `westfort-nw-ne-sw-se` | 270 | 3 |  |  |
| 152 | `westfort-nw-ne-se-sw` | 251 | 6 | 22 | |
| 153 | `westfort-nw-ne-se-se` | 284 | 6 |  |  |
| 154 | `westfort-nw-ne-se-nw` | 519 | 11 | 16 | |
| 155 | `westfort-nw-ne-se-ne` | 252 | 2 |  | |
| 156 | `westfort-nw-ne-nw-sw` | 412 | 10 |  | Yonge Court, Empire Avenue West |
| 157 | `westfort-nw-ne-nw-se` | 350 | 8 |  | |
| 158 | `westfort-nw-ne-nw-nw` | 381 | 4 |  |  |
| 159 | `westfort-nw-ne-ne-se` | 350 | 7 |  |  |
| 160 | `westfort-ne-sw-nw` | 493 | 9 | 8 | |
| 161 | `westfort-ne-se` | 352 | 10 | 46 | Grand Point Road, Whiskeyjack Crescent, 110th Avenue, Point Place, Kingsley Avenue, 107th Street, 108th Street, 109th Street, 110th Street, 111th Street, 112th Street, 113th Street, 114th Street, 115th Street, Horace Street, Roy Street, Terence Street |
| 162 | `westfort-ne-nw-sw-sw` | 304 | 4 |  |  |
| 163 | `westfort-ne-nw-sw-nw` | 292 | 3 |  |  |
| 164 | `westfort-ne-nw-sw-ne` | 249 | 6 | 2 |  |
| 165 | `mcintyre-sw-sw` | 480 | 13 | 31 | Granite Road, John St. Road, Twin City Crossroad |
| 166 | `mcintyre-sw-se` | 288 | 5 | 35 |  |
| 167 | `mcintyre-se-nw-nw` | 476 | 9 | 25 | Fireweed Court, Granite Road, John St. Road, Longbow Crescent, Bishop Court |
| 168 | `mcintyre-se-nw-ne-sw` | 371 | 3 |  | Fireweed Court, Huntsmen Court, John St. Road, Longbow Crescent |
| 169 | `mcintyre-se-nw-ne-se` | 361 | 6 | 6 | John St. Road |
| 170 | `mcintyre-se-nw-ne-nw` | 278 | 8 |  | Longbow Crescent, Bishop Court |
| 171 | `mcintyre-se-ne-sw` | 323 | 10 | 2 | John St. Road |
| 172 | `mcintyre-se-ne-nw-sw` | 284 | 5 |  |  |
| 173 | `mcintyre-se-ne-nw-se` | 365 | 9 |  |  |
| 174 | `mcintyre-se-ne-ne-nw` | 386 | 9 | 3 | Renfrew Road |
| 175 | `mcintyre-nw-se` | 445 | 13 | 54 | Granite Road |
| 176 | `mcintyre-nw-nw` | 330 | 6 | 60 |  |
| 177 | `mcintyre-ne-sw-se-sw` | 324 | 12 | 1 | Aquamarine Court, Ruby Court, Silverstone Court, Topaz Crescent |
| 178 | `mcintyre-ne-sw-se-se-sw` | 307 | 8 |  | Parsonage Street |
| 179 | `mcintyre-ne-sw-se-se-ne` | 478 | 14 |  |  |
| 180 | `mcintyre-ne-sw-ne` | 379 | 3 | 21 | Tuscany Court, Colville Avenue, Cecil Avenue |
| 181 | `mcintyre-ne-se-sw-sw-sw` | 424 | 6 | 4 | Jackson Street |
| 182 | `mcintyre-ne-se-nw` | 479 | 6 | 47 | Edith Avenue, Colville Avenue, Antonia Street, Brighton Avenue, Cecil Avenue, Jackson Street, Kingsley (p.a.) Avenue, Penrose Street, Sterling Avenue |
| 183 | `mcintyre-ne-nw` | 387 | 8 | 44 | Wilen Road |
| 184 | `neebing-sw-sw` | 386 | 7 | 29 | Brannan Lane, Greengate Circ |
| 185 | `neebing-sw-se` | 264 | 3 | 6 | Greengate Circ |
| 186 | `neebing-sw-ne` | 457 | 6 | 39 | Brannan Lane, Greengate Circ, Southcliff Place, Mount Vista Drive, Ouimet Drive, Rockcliff Crescent, Rockcliff Drive, Southcliff Avenue |
| 187 | `neebing-se-1` | 462 | 6 | 19 | Foothill Drive, Mount McRae Court, Mount McRae Crescent, Meadpw Place |
| 188 | `neebing-nw-sw-ne` | 473 | 14 | 19 | Sparrow Drive |
| 189 | `neebing-nw-se-nw` | 319 | 13 | 1 | Fortuna Drive |
| 190 | `neebing-nw-ne` | 336 | 7 | 8 |  |
| 191 | `neebing-ne-sw` | 562 | 10 | 24 | John Paterson Drive, Derek Burney Drive, Derek Burney Place |
| 192 | `neebing-ne-nw` | 277 | 5 | 99 | Derek Burney Drive, Kitchener Street, Scott Street |
| 193 | `neebing-ne-ne-sw-sw` | 330 | 3 |  |  |
| 194 | `neebing-ne-ne-sw-nw` | 566 | 8 | 68 | Raccoon Square, Deer Court, Toronto Street |
| 195 | `red-river-sw-sw` | 627 | 19 | 37 | Fieldstone Place, Lexington Crescent, South Creek Square, 14th Avenue, 9th Avenue, Burwood Drive |
| 196 | `red-river-nw-sw` | 359 | 7 |  | Gabriella Court |
| 197 | `red-river-nw-se-nw` | 479 | 7 | 35 |  |
| 198 | `red-river-nw-se-ne` | 327 | 13 |  |  |
| 199 | `red-river-nw-ne-ne` | 348 | 10 | 4 |  |
| 200 | `red-river-ne-sw-sw` | 411 | 17 |  |  |
| 201 | `red-river-ne-sw-se-sw` | 541 | 10 |  |  |
| 202 | `red-river-ne-sw-nw-se` | 511 | 9 |  | Oak Place |
| 203 | `red-river-ne-sw-ne` | 480 | 10 |  |  |
| 204 | `red-river-ne-se-nw` | 460 | 7 |  | St. Patrick's Square |
| 205 | `red-river-ne-se-ne` | 405 | 8 | 1 | St. George Avenue, St. Joseph Street, St. Vincent Avenue, St. John Street |
| 206 | `red-river-ne-nw-sw` | 312 | 9 |  |  |
| 207 | `red-river-ne-nw-se` | 390 | 8 |  |  |
| 208 | `red-river-ne-nw-ne` | 276 | 11 |  |  |
| 209 | `red-river-ne-ne-sw` | 461 | 11 |  |  |
| 210 | `red-river-ne-ne-se` | 320 | 8 |  |  |
| 211 | `red-river-ne-ne-nw` | 466 | 8 | 10 |  |
| 212 | `northwood-sw-sw` | 330 | 12 |  | Riverview Drive West |
| 213 | `northwood-sw-se-ne` | 530 | 14 |  | Riverview Drive West |
| 214 | `northwood-sw-nw-ne` | 609 | 13 |  | |
| 215 | `northwood-sw-ne` | 473 | 5 |  | |
| 216 | `northwood-se-sw` | 466 | 12 |  | Riverview Drive West |
| 217 | `northwood-se-nw` | 304 | 3 |  |  |
| 218 | `northwood-nw-sw` | 312 | 4 |  | Ryerson Place |
| 219 | `northwood-nw-se-sw` | 429 | 6 |  | |
| 220 | `northwood-nw-se-ne` | 294 | 8 |  | |
| 221 | `northwood-nw-ne` | 393 | 10 | 1 |  |
| 222 | `northwood-ne` | 716 | 19 | 11 | Tarbutt Street North |
| 223 | `current-river-sw-sw-ne` | 565 | 9 |  | St. James Street, St. Paul Street |
| 224 | `current-river-sw-se-nw-nw` | 436 | 11 |  | St. James Street |
| 225 | `current-river-sw-se-nw-ne` | 267 | 3 | 4 |  |
| 226 | `current-river-sw-nw-se-nw` | 389 | 14 | 2 | Blaquier Avenue |
| 227 | `current-river-sw-nw-se-ne` | 511 | 8 |  | Blaquier Avenue |
| 228 | `current-river-sw-nw-ne` | 348 | 3 | 3 | St. Clair Avenue, Granby Avenue, Ottawa Avenue |
| 229 | `current-river-sw-ne-sw-sw` | 286 | 5 |  |  |
| 230 | `current-river-sw-ne-sw-nw` | 280 | 4 |  | St. Clair Avenue |
| 231 | `current-river-sw-ne-se` | 305 | 10 | 10 | Strathy Street |
| 232 | `current-river-sw-ne-nw` | 405 | 5 | 9 | Frederick Street, Granby Avenue, Kingsley (p.a.) Avenue, Nipissing Avenue, Ottawa Avenue |
| 233 | `current-river-sw-ne-ne` | 361 | 7 | 2 |  |
| 234 | `current-river-se-nw-sw` | 347 | 5 | 7 | Shipyard Drive |
| 235 | `current-river-se-nw-nw-sw` | 571 | 12 |  |  |
| 236 | `current-river-ne` | 369 | 3 | 12 | Frederick Street, Highway 11-17 |
