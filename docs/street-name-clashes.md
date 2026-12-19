# Thunder Bay: City name vs OSM name along the City's line

Read-only investigation, 2026-12-18. Sources: the City street network (`citynet/streets.json`), the 2026-12-16 OSM clip (`tb/hw.opl`), City address points (snapshot 71), `candidates` in tool.db, and OSM way histories plus changeset comments. In all, 45 way histories, 18 changesets, 2 node histories and one block page were fetched from the API.
Scripts and evidence are in `C:/Users/kk/AppData/Local/Temp/claude/s/264907588089/scratchpad/clash/`:
- `analyze.py` writes `out.txt`.
- `near.py` and `addrseg.py` are probes.
- `hist.txt` holds the way histories.
- `plot_*.png` are rough maps.

## Clashes found on the way that the brief doesn't list
- **South Creek Bay, run 195.** OSM's w75285638 "South Creek Bay" (131 m) lies on the City's SOUTH CREEK ST 300–323. The City has addresses 300–323 South Creek St there. OSM's South Creek Bay starts one block too far south.
- **Shipyard Road.** OSM's second "Shipyard Road", w75160278 (2.9 km), was unnamed in CanVec until inah_telenav named it in 2017 (armchair). The City calls it HODDER AVE TRUCK BY-PASS.
- **Sandy Beach Road.** The City's SANDY BEACH RD 401–500 runs south from the Grand Point junction. OSM calls it "Chippewa Park Road" (w75163271, w75163803).

## Things that apply to every name

- **The OSM addresses are no evidence for OSM's names.** Every nearby `addr:street` node on these streets carries `source=CanVec 6.0 - NRCan`. They come from the same 2010 import as the road names (MikeyCarter, 2010-08-29/30), and a 2018 pass only changed `addr:city`. They are CanVec range endpoints, not building addresses, though many carry the City's current numbers under the OSM name. Examples: Paquette Road 1810–2274 along Granite, and Southridge Place 2168–2189. At St. Patrick's Square, Red River Road 430/450/466/472/486 match City numbers; 456 and 458 don't. **Conflation should expect some to sit near the new points under the old name.**
- **No human ever set a disputed name in the spelling group.** The only name edits on those ways are double-space cleanups by JOSM validators: "Mount  McCrae" in 2018 and "Green  Gate" in 2015.
- **Most names that humans did set came from armchair work:**
  - inah_telenav (2017, "Bing, Geobase roads, Canvec") named Fireweed Bay, Lynx Crescent (the Raccoon stub), Porcupine Boulevard, and the Tuscany stub (first as "Aquamarine Drive").
  - Memoire (2021, "Added roads", Bing) renamed the Tuscany stub to "Tuscany Drive" and created the Silverstone stubs.
  - Rps333 (2023, Maxar, "fixing notes") created Fieldstone Street and South Creek Street.
  - wordbird (2024) created Aquamarine Drive ("local knowledge; aerial imagery") and the South Creek loop (that changeset wasn't fetched).
  - The exception is Yonge Street: subligar named w75154506 in 2014. I didn't fetch that changeset. subligar cites "local knowledge;survey" elsewhere.
  - **There is no evidence that anyone surveyed a disputed name.**
- **The coverage % in the brief overstates OSM on short spurs.** With a 25 m snap, a 25–30 m City spur reads as "covered" by the main road. For Oak Place and Aquamarine Court, the endpoints show no OSM way at all.
- **CIRC means Circle.** That follows the `CADILLAC CIRC = Cadillac Circle` override, and accordeur does not expand CIRC. Greengate needs an override whatever is decided.

## Summary

Verdicts: **City** = City right (rename the OSM way). **OSM** = OSM right (override to OSM's name). **Spur** = OSM missing a spur or wrongly extended (split or add). **Sign** = check the sign.

| City name (addr, runs) | OSM now | Verdict | What to do in OSM / config | Conf. |
|---|---|---|---|---|
| Mount McRae Court (7) + Crescent (21), 187 | Mount McCrae Court / Crescent | City | Rename w75168794, w75168047 | Medium |
| Huntsmen Court (8), 168 | Huntsman Court | City | Rename w75290303 (v1, never edited) | Medium |
| John Paterson Drive (3), 191 | John Patterson Drive | City | Rename w75149754, w75152809, w75153068 | Medium |
| Brannan Lane (5), 184/186 | Brannon Lane | Sign (lean City) | If City: rename w75164723 | Med-low |
| Twin City Crossroad (10), 165 | Twin City Crossroads | Sign (lean OSM) | If OSM: override `TWIN CITY CROSSROAD = Twin City Crossroads` | Low |
| Blaquier Avenue (8), 226/227 | Blaquier Street | Sign (lean City) | If City: rename w75148706 | Med-low |
| Shipyard Drive (8), 234 | Shipyard Road | Sign (lean City) | If City: rename the 6 ways w75163042, w75166320, w524808970, w75151892, w486046305, w486046306 | Med-low |
| Greengate Circ (33), 184–186 | Greengate Crescent (loop), Green Gate Circle (north leg), Falconcrest Drive (west of 20th Side Rd) | City + Spur | Rename w75169137 and w75170466 to Greengate Circle. Split w75151189 at 20th Side Rd (-89.36099, 48.32022) and name the ~230 m west piece Greengate Circle (recommended; only address 1027 depends on it). Override `GREENGATE CIRC = Greengate Circle` | Medium |
| Fireweed Court (16), 167/168 | Fireweed Bay | Spur | Split w373855545 at Sunflower St (-89.28774, 48.44923); west ~119 m → Fireweed Court | High |
| Ruby Court (9), 177 | Ruby Crescent | Spur | Split w373856022 at Aquamarine Dr (-89.26649, 48.46356); west ~92 m → Ruby Court | High |
| Silverstone Court (5), 177 | Silverstone Place | City | Rename the 26 m stub w964172888 to Silverstone Court | High |
| Aquamarine Court (7), 177 | (no way) | Spur | Add a ~27 m residential way off Aquamarine Dr (-89.26620, 48.46164) WSW to about (-89.26650, 48.46149); check imagery for its length | Med-high |
| Tuscany Court (14), 180 | Tuscany Drive | City | Rename the 90 m stub w373855522 to Tuscany Court | High |
| Fieldstone Place (12), 195 | Fieldstone Street | Spur / Sign | Either split w1132160405 at South Creek St (network), or rename all of it from Summerhill down (addresses). See section | Medium |
| South Creek Square (9), 195 | South Creek Street (61 m closed loop + 11 m stem) | City + Spur | Rename the loop w1307323360 to South Creek Square. Split w1132160404 at the corner node (-89.27161, 48.42747) and give the 11 m stem to the Square | Medium |
| Yonge Court (24), 149/156 | Yonge Street | Spur | Split w75154506 at Christina St W (-89.28779, 48.37051); north ~73 m and both T arms w75158602, w75167679 → Yonge Court | Med-high |
| Oak Place (6), 202 | (no way) | Spur | Add a ~24 m way from the Oak Ave bend (-89.25058, 48.44049) SE to about (-89.25033, 48.44032); check imagery | Medium |
| Southcliff Place (7), 186 | Southridge Place | City (sign advised) | Rename w75160252 and the turning loop w75170393. (Southcliff Ave, PROPOSED in the City network but with 15 addresses, has no OSM road: out of scope, check imagery) | Medium |
| Raccoon Square (5), 194 | Lynx Crescent (31 m stub) | City | Rename the stub w299141830 to Raccoon Square | High |
| Granite Road (50), 165/167/175 | Paquette Road | City | Rename w75287779, w75292437, w75294955 (all v1, never edited) | High |
| Grand Point Road (11), 161 | Sandy Beach Road | City | Rename w75147671 (v1) | Med-high |
| Whiskeyjack Crescent (18), 161 | Sandy Beach Road | City | Rename the loop ways w75167520, w75153490 | Med-high |
| Lexington Crescent (27), 195 | Summerhill Drive + Clearwater Way | Spur | Split w75292505 at Fieldstone (-89.26552, 48.42836); its east loop part plus all of w75287175 → Lexington Crescent | High |
| Edith Avenue (12), 182 | Arnold Avenue | City | Rename w75146999 (v1). Arnold Ave, PROPOSED in the City network, is out of scope; check imagery before adding it | Med-high |
| Fortuna Drive (6), 189 | Baccus Drive | Spur | Split w75149833 at the corner (-89.35341, 48.36561); the E–W ~93 m piece → Fortuna Drive | Medium |
| St. Patrick's Square (18), 204 | Red River Road / New Street | Spur + Sign | Split w75163773 (New St) at (-89.23061, 48.43696); north ~110 m → St. Patrick's Square. Keep Red River Road on the arterial unless signed otherwise | Med-low |
| Tarbutt Street North (1, #300), 222 | Tarbutt Street | OSM | Override `TARBUTT ST N = Tarbutt Street`, matching the decided `TARBUTT ST S`. No collision | Medium |

### Sign / imagery checks, in priority order

1. **Twin City Crossroad(s).** Look for "Crossroad" vs "Crossroads" on any sign.
2. **St. Patrick's Square.** Is the local road south of the square signed St. Patrick's Square, and is the Red River Rd frontage between Waverly and High St? Where does the New Street sign stop?
3. **Fieldstone Place.** Does the Place sign start at Summerhill Dr or at South Creek St?
4. **Shipyard Drive/Road, Blaquier Avenue/Street, Brannan/Brannon Lane.** Read the sign blade.
5. **Southcliff/Southridge Place.** Read the sign at Hawkridge Dr. The 2010 data had the same house numbers under Southridge, so this may be a rename and older Street View may show the old sign.
6. **Fortuna Drive.** Is the bottom leg signed, and is it a private condo lane? 5 of its 6 addresses are "Address Only".
7. **Yonge Court.** Is there a sign at Christina St W / Yonge? Are the T arms public or private?
8. **Greengate.** Read the signs at Falconcrest/20th Side Rd and at Brannan Lane. Is it "Greengate" or "Green Gate", and is the loop a Circle or a Crescent?
9. **Oak Place.** Is there a signed lane? Its numbers (101–119, all odd) fill exactly the gap in Oak Avenue's odd side between 93 and 125. So these may be Oak Ave lots served by a lane.
10. **Imagery only:** the lengths of the Oak Place and Aquamarine Court spurs.

The rest are spelling cases nobody has verified on the ground: McRae, Huntsmen, Paterson. A sign check is cheap, but the data already favour the City. For Mount McRae, if the street is named after a local peak, the official geographic-names spelling may be a cheaper lookup than a sign. That is unverified and doesn't change the verdict.

---

## Spelling or suffix

### Mount McRae Court / Crescent → Mount McCrae (run 187)
- **City:** MOUNT MCRAE CT is 98 m (201–236). MOUNT MCRAE CRES is 521 m (301–356). They share a junction. Addresses are 7 on the Court and 21 on the Crescent, all ROOT MCRAE. There is no McCrae anywhere in the City data.
- **OSM:** w75168794 "Mount McCrae Court" and w75168047 "Mount McCrae Crescent" are CanVec v1 from 2010 ("Mount  McCrae", double space). The v2 edit in 2018 was Matthew Darwin's "Remove duplicate spaces" (JOSM checker), not a survey.
- **OSM addresses:** McCrae Court 200/212/218/230 and McCrae Crescent 301/306/351/356, all CanVec.
- **Verdict: City right, medium.** No human ever chose the double-c spelling. The City's network and its 28 addresses agree.

### Huntsmen Court → Huntsman Court (run 168)
- **City:** a 45 m stub off Saxon Dr (200–213), with 8 addresses.
- **OSM:** w75290303 "Huntsman Court", CanVec v1, never edited since 2010. OSM addresses are Huntsman Court 200/201/212/213 (CanVec).
- **Verdict: City right, medium.** Nothing in OSM was ever checked.

### John Paterson Drive → John Patterson Drive (run 191)
- **City:** 2 segments, 273 m, with 3 "Address Only" points (405/411/417). Elsewhere the City has a separate PATTERSON RD spelled with tt, so its single-t here looks deliberate.
- **OSM:** w75149754, w75152809, w75153068, CanVec 2010. Later edits were geometry by ELadner 2015 and Jstwn 2016, and highway class by Jarek 2021. The name was never touched. OSM addresses are 401, 417 and 469 (CanVec, moved by eireidium in 2022 without a name change).
- **Verdict: City right, medium.**

### Brannan Lane → Brannon Lane (runs 184, 186)
- **City:** 3 segments, 220 m (1001–1018), with 5 addresses. The numbers run on into Greengate (1021+).
- **OSM:** w75164723 "Brannon Lane", CanVec 2010. v2 in 2015 was subligar's "mtn rd area cleanup | local knowledge;survey;bing", which removed only the `source` tag and left the name. That is weak support for OSM: a local mapper passed by and didn't object. OSM addresses are Brannon Lane 1009/1015/1016 (CanVec).
- **Verdict: check the sign, lean City, medium-low.**

### Twin City Crossroad → Twin City Crossroads (run 165)
- **City:** 4 segments, 4.3 km, with 10 addresses. The City's STREET is the full string "TWIN CITY CROSSROAD", not a truncation: longer names exist in the network.
- **OSM:** w75349638, w75349300, w75346470 and w75347668, CanVec 2010. Several later humans edited them without touching the name:
  - Himké (class, 2024).
  - dawsonjones and wordbird.
  - biglake3, who surveyed surfaces with StreetComplete on 2026-01-31. StreetComplete doesn't ask about names, though.
  - Two OSM addresses in Oliver Paipoonge also use the plural (CanVec).
- **Oliver Paipoonge's own address data (tracker DB) is mixed:** CROSSROADS 7, CROSS RD 5, CROSSROAD 4, CROSSRD 1.
- **Verdict: check the sign, lean OSM (plural), low.** This is the most genuinely unclear name on the list.

### Blaquier Avenue → Blaquier Street (runs 226, 227)
- **City:** BLAQUIER AVE, 149 m (105–128), with 8 addresses. No other Blaquier exists.
- **OSM:** w75148706 "Blaquier Street", CanVec 2010. v2 in 2025 was biglake3's StreetComplete survey for surface only. OSM addresses are Blaquier Street 105/106/108/129 (CanVec; 129 moved by subligar in 2021).
- **Verdict: check the sign, lean City, medium-low.**

### Shipyard Drive → Shipyard Road (run 234)
- **City:** 3 segments, 1.25 km (1–550), with 8 addresses (187–550). The City has no Shipyard Rd at all.
- **OSM:** 6 ways all named "Shipyard Road", CanVec. Several locals edited them without changing the name: Adam Martin and subligar (2014–15), Hack-o-lantern (2017), and wordbird (2024, "local knowledge"). OSM addresses are 89 (twice) and 531 (CanVec).
- **Side note:** a second OSM "Shipyard Road", w75160278 (2.9 km), was unnamed until inah_telenav named it in 2017. The City calls it HODDER AVE TRUCK BY-PASS. That one is probably wrong in OSM too.
- **Verdict: check the sign, lean City, medium-low.**

### Greengate Circ (runs 184–186)
**What the City has.** All 4 segments are GREENGATE CIRC, and CIRC means Circle:
- The loop, 1021–1080, 627 m, south of 20th Side Rd.
- A straight 90 m piece, 1000–1019, closing the loop on its north side.
- An 80 m connector, 1-1 with no addresses, east to the 20th Side Rd / Falconcrest junction at (-89.36099, 48.32022). The City's Falconcrest (2100+) starts there.
- The north leg, 1081–1111, 339 m up to Brannan Lane.

The 33 addresses run 1026–1080 on the loop and 1081–1110 on the north leg: one continuous number series.

**What OSM has.** All CanVec from 2010:
- w75169137 "Greengate Crescent" is the loop. It is v1, never edited.
- w75170466 "Green Gate Circle" is the north leg. Its v2 was the 2015 double-space cleanup.
- w75151189 "Falconcrest Drive" carries on about 230 m west of 20th Side Rd. It covers the City's 80 m connector and the 90 m closing piece, up to the loop's west corner.
- OSM addresses: Greengate Crescent 1080 (twice), Green Gate Circle 1090/1091/1105/1110, and Falconcrest Drive 1090 (twice; CanVec misfiled these).

**Which spelling and suffix fits which piece.** "Greengate", one word, fits the loop (OSM agrees). "Circle" fits the north leg (OSM agrees, but spells it "Green Gate"). The City joins them as one Greengate Circle. One number series across both pieces argues for a single name. A crescent plus a separate circle sharing numbers 1021–1111 would be odd.

**Verdict: City right, medium.**
- Rename w75169137 and w75170466 to "Greengate Circle".
- Split w75151189 at 20th Side Rd and name the west ~230 m "Greengate Circle". This is recommended, but only 1027 is closer to that piece than to the loop, so it doesn't block the import.
- Add the override `GREENGATE CIRC = Greengate Circle`.
- Sign check: one word or two, and Circle or Crescent on the loop.

## Court or place beside a main road

### Fireweed Court → Fireweed Bay (runs 167, 168)
- **City:** FIREWEED BAY is 271 m (501–566) and ends at Sunflower St (-89.28774, 48.44923). FIREWEED CT carries on west for 119 m (569–598). Addresses are Bay 500–567 (27) and Court 568–599 (16).
- **OSM:** w373855545 "Fireweed Bay" is 395 m and runs through the Sunflower St junction to the court's end.
  - It was created unnamed in 2015.
  - inah_telenav named the whole way in 2017 (armchair).
  - Memoire made a geometry edit in 2021.
  - OSM has no Fireweed addresses.
- **Verdict: OSM wrongly extended, high.** Split at Sunflower St and name the west ~119 m "Fireweed Court".

### Ruby Court → Ruby Crescent (run 177)
- **City:** RUBY CRES is 327 m (300–335) and ends at Aquamarine Dr (-89.26649, 48.46356). RUBY CT carries on west for 92 m (409–422). Addresses are Crescent 300–340 and Court 409–427, two separate series.
- **OSM:** w373856022 "Ruby Crescent" is 426 m and runs through the Aquamarine junction to (-89.26775, 48.46352). Its v1 (srividya_c, 2015) already carried `source=CanVec`, so the name probably came through a split. The 16 later edits were geometry only. OSM addresses are Ruby Crescent 339/340, buildings near the junction.
- **Verdict: OSM wrongly extended, high.** Split at Aquamarine Dr and name the west ~92 m "Ruby Court".

### Silverstone Court → Silverstone Place (run 177)
- **City:** SILVERSTONE PL runs east–west (401–440). SILVERSTONE CT is a 32 m stub south from (-89.26519, 48.46241), numbered 301–310 (5 addresses).
- **OSM:** w964172888 "Silverstone Place" is exactly that 26 m stub. It is a separate way, v1, created by Memoire in 2021 ("Added roads", Bing; the name was inferred). OSM addresses are Silverstone Place 401–440, the Place's own numbers.
- **Verdict: City right (rename the stub), high.** Rename w964172888 to "Silverstone Court".

### Aquamarine Court → (nothing) (run 177)
- **City:** AQUAMARINE CT is 27 m (600–609), heading WSW from the Aquamarine Dr bend at (-89.26620, 48.46164). It has 7 addresses (600–612). The City network marks Aquamarine Dr itself as PROPOSED COLLECTOR, but it is built and addressed.
- **OSM:** w1307363708 "Aquamarine Drive" was created by wordbird in 2024 (local knowledge plus imagery, "adding construction area"). It runs (-89.26643, 48.46237) → (-89.26552, 48.46097), along the Drive. OSM has no way on the court. The 83% in the brief is just the 25 m snap.
- **Verdict: OSM missing a spur, medium-high.** Add a short residential way "Aquamarine Court" from the Drive at about (-89.26620, 48.46164) to (-89.26650, 48.46149). Check imagery for the built length, since it is a new subdivision.

### Tuscany Court → Tuscany Drive (run 180)
- **City:** TUSCANY DR ends at Aquamarine Dr (-89.26652, 48.46520). TUSCANY CT carries on west for 89 m (501–524). Addresses are Drive 400–495 and Court 500–525.
- **OSM:** w373855522 is a separate 90 m way covering exactly the court.
  - srividya_c created it unnamed in 2015.
  - inah_telenav named it "Aquamarine Drive" in 2017.
  - Memoire renamed it "Tuscany Drive" in 2021 (armchair).
  - v4 is redacted. It was followed by a DWG revert in 2022 of a different user's Google-copied data, so we can't see what v4 did.
  - Only geometry edits came after.
- **Verdict: City right (rename the stub), high.** Rename w373855522 to "Tuscany Court".

### Fieldstone Place → Fieldstone Street (run 195)
- **City network** has three blocks:
  - FIELDSTONE ST 600–631, north of Summerhill (OSM w75292808 agrees).
  - FIELDSTONE ST 700–709, a 102 m block from Summerhill south to South Creek St.
  - FIELDSTONE PL 714–737, 82 m south of South Creek.
- **City addresses:** all 12 Fieldstone Pl addresses are 701–737. 701, 705 and 709 sit on the 700–709 "Fieldstone St" block. No Fieldstone St address is in the 700s; they are all 607–631.
- **OSM:** w1132160405 "Fieldstone Street" is 188 m. It runs from Summerhill (-89.26552, 48.42836) through South Creek down to the south end. It was created by Rps333 in 2023 (armchair, "fixing notes"); Cmbc0883 adjusted it in 2025.
- **The two City sources disagree on where the Place starts:**
  - The network says split at South Creek St (-89.26554, 48.42744) and name only the south ~80 m.
  - The addresses say Fieldstone Place starts at Summerhill, so rename all of w1132160405.
- **Verdict: OSM wrongly extended, medium. Check the sign for the split point.**

### South Creek Square → South Creek Street (run 195)
- **City:** SOUTH CREEK SQ is a 26 m stub (400–415) heading SW from the South Creek St corner (-89.27161, 48.42747). It has 9 addresses (400–416) around it.
- **OSM:** w1307323360 is a 61 m closed loop (20 nodes), a turning circle just SW of that corner. wordbird created it as "South Creek Street" in 2024. That changeset wasn't fetched, but wordbird cites local knowledge elsewhere, which is why confidence is lower. w1132160404 "South Creek Street" starts on the loop: its first ~11 m, from (-89.27168, 48.42738) to the corner node (-89.27161, 48.42747), is the Square's stem.
- **Verdict: City right, plus a small split, medium.** Rename w1307323360 to "South Creek Square". Split w1132160404 at the corner node and give the 11 m stem the same name.
- **Side note:** OSM's w75285638 "South Creek Bay" (131 m) lies on the City's SOUTH CREEK ST 300–323 (City addresses 300–323 South Creek St). OSM's South Creek Bay starts one block too far south.

### Yonge Court → Yonge Street (runs 149, 156)
- **City:** YONGE ST ends at Christina St W (-89.28778, 48.37051). YONGE CT carries on north for 59 m (317–430). All 24 addresses are "Address Only" (likely units): 316–330 east of the court and 400–430 west of it. They sit 40–90 m from the City's short line.
- **OSM:**
  - w75154506 "Yonge Street" runs past Christina about 73 m north to (-89.28780, 48.37117). It was CanVec "None", then named by subligar in 2014.
  - There it meets a T of two CanVec ways, also "Yonge Street": w75158602 (77 m west) and w75167679 (65 m east). Most of the 24 addresses are 13–26 m from these arms.
- **Verdict: OSM wrongly extended, medium-high.**
  - Split w75154506 at Christina St W and name the north stub "Yonge Court".
  - Rename w75158602 and w75167679 to "Yonge Court".
  - Sign check: are the arms a public court or a private lane?
  - **Precedent:** Heath Court, one block east, has the same stem-plus-T shape and is already "Heath Court" in OSM (w75153468, w75158413, w75166986).
  - Whoever named Yonge (subligar, 2014) may have had local knowledge, but they named the CanVec "None" way as a whole and probably didn't look at the court separately.

### Oak Place → (nothing) (run 202)
- **City:** OAK PL is a 24 m spur SE from the Oak Ave bend at (-89.25051, 48.44050). It has 6 addresses (101, 105, 109, 113, 117, 119), all odd. They fill exactly the gap in Oak Avenue's odd numbers between 93 and 125. So these could be Oak Ave–numbered lots reached by a short lane that the City names Oak Place.
- **OSM:** Oak Avenue is two CanVec v1 ways, w75288555 and w75293270, meeting at the bend. No way runs on the spur.
- **Verdict: OSM missing a spur, medium. Check the sign.** Add about 24 m of residential way "Oak Place" from the bend toward (-89.25033, 48.44032), if imagery and a sign confirm a lane.

### Southcliff Place → Southridge Place (run 186)
- **City:** SOUTHCLIFF PL is 71 m NW from the Hawkridge Dr junction (2162–2199). It continues the City's SOUTHCLIFF AVE (2100–2159, PROPOSED LOCAL ROAD) across Hawkridge, and the numbering is continuous. Addresses are 7 on the Place (2168–2192) and 15 on the proposed Avenue. The name Southridge appears nowhere in the City data.
- **OSM:** w75160252 (48 m) and w75170393 (106 m closed turning loop), both "Southridge Place", CanVec 2010. wordbird's 2025 edit was "land cover, road detail" from imagery. OSM addresses are Southridge Place 2168/2173/2184/2189 (CanVec), the same numbers under the old name.
- **Verdict: City right, medium.** Rename both ways. The same numbers under a different name in 2010 suggest a rename (or a CanVec error), and old Street View may show the old sign. Southcliff Ave is PROPOSED in the City network, yet it has 13 Regular Property and 2 City Owned addresses, and Aquamarine Dr shows a PROPOSED road can be built. Adding it is out of scope here; check imagery.

### Raccoon Square → Lynx Crescent stub (run 194)
- **City:** RACCOON SQ is a 33 m stub ENE from the Porcupine Blvd / Lynx Cres junction (-89.30399, 48.38861), numbered 200–215. It has 5 addresses (200–216).
- **OSM:** w299141830 is a separate 31 m way covering exactly the stub, with 6 unnamed service driveways (2022) fanning from its end. subligar created it unnamed in 2014 ("local knowledge;survey"). inah_telenav named it "Lynx Crescent" in 2017 (armchair).
- **Verdict: City right (rename the stub), high.** Rename w299141830 to "Raccoon Square".

## A different name altogether

### Granite Road → Paquette Road (runs 165, 167, 175)
- **City:** GRANITE RD is 3 segments, 2.2 km (1811–2360), a dead-end east–west road south of and parallel to Paquette Rd. It meets Toms Rd and Community Hall Rd. It has 50 addresses (1810–2360).
- **The City's PAQUETTE RD** runs about 410 m north (1295–1924), with 55 addresses. Run 175's 12 PAQUETTE candidates (1826–1929) are on that northern road.
- **OSM:** w75287779, w75292437, w75294955, all "Paquette Road", CanVec v1 from 2010, **never edited**. OSM therefore has two parallel Paquette Roads with overlapping numbers (1771–1924 north, 1811–1930 south). OSM addresses are Paquette Road 1810–2274 along Granite (CanVec).
- **Verdict: City right, high.** Rename the 3 ways to "Granite Road". Duplicate number ranges on two same-named parallel roads can't both be right, and the City has both roads and both names.

### Grand Point Road and Whiskeyjack Crescent → Sandy Beach Road (run 161)
- **City:**
  - SANDY BEACH RD is the through road, with 39 addresses (300–384), all City-owned lots.
  - WHISKEYJACK CRES is the 842 m loop east of it (101–260), with 18 addresses (220–256).
  - GRAND POINT RD is a 498 m spur ESE from the junction at (-89.20994, 48.31882) (401–820), with 19 addresses (11 used).
- **OSM:**
  - The loop is w75167520 and w75153490: residential, CanVec, with HikerGuy5 geometry edits in 2024.
  - The spur is w75147671: CanVec v1, never edited.
  - All are "Sandy Beach Road", the name of the secondary through road. Those are separate ways, so no split is needed.
  - OSM addresses are only Sandy Beach Road numbers (CanVec).
- **Verdict: City right, medium-high.** Rename w75147671 to "Grand Point Road" and w75167520 plus w75153490 to "Whiskeyjack Crescent". A side loop and spur taking the through road's name is a typical CanVec pattern.
- **Side note:** south of that junction, the City's SANDY BEACH RD 401–500 is OSM's "Chippewa Park Road". That is out of scope here.

### Lexington Crescent → Summerhill Drive / Clearwater Way (run 195)
- **City:** LEXINGTON CRES is a 322 m crescent east of Fieldstone St. It leaves at Summerhill (-89.26556, 48.42836) and rejoins at Clearwater (-89.26555, 48.42963), numbered 700–785. It has 27 addresses (700–784). The City's Summerhill and Clearwater both end at Fieldstone.
- **OSM:**
  - w75292505 "Summerhill Drive" (1187 m) carries on east of Fieldstone around the south and east sides of the crescent.
  - w75287175 "Clearwater Way" (95 m) is the crescent's north side.
  - Both are CanVec. subligar removed only the source tags; later edits were geometry.
  - OSM's Fieldstone Street w75292808 already sits on the City's straight Fieldstone St.
- **Verdict: OSM wrongly extended, high.** Split w75292505 at Fieldstone (-89.26552, 48.42836). Rename its east part plus all of w75287175 to "Lexington Crescent".

### Edith Avenue → Arnold Avenue (run 182)
- **City:** EDITH AVE is the built 181 m road east of Balsam St at 48.4649 (1–188), with 12 addresses (130–179). ARNOLD AVE is a separate **PROPOSED** 244 m road about 84 m south, with 2 addresses (168, 188).
- **OSM:** w75146999 "Arnold Avenue" sits on Edith, CanVec v1, never edited. OSM addresses are Arnold Avenue 168 (twice, CanVec). The City has both 168 Edith (City Owned) and 168 Arnold.
- **Verdict: City right, medium-high.** Rename w75146999 to "Edith Avenue". Arnold Ave is PROPOSED; whether it is built is out of scope, so check imagery before adding it.

### Fortuna Drive → Baccus Drive (run 189)
- **City:** the roads form a triangle:
  - POMONA DR is the diagonal side.
  - BACCUS DR is the N–S east side (319–328), plus a 20 m stub south (311–318).
  - FORTUNA DR is the 93 m E–W bottom side (range 201–400), from Pomona (-89.35464, 48.36544) to the corner with Baccus (-89.35341, 48.36561). It has 6 addresses (301–309), 5 of them "Address Only".
- **OSM:** w75149833 "Baccus Drive" (175 m) and w75160273 "Pomona Drive" share both endpoints. So the Baccus way runs along the bottom and turns the corner up the east side. Both are CanVec v1, never edited. There are no Fortuna addresses in OSM.
- **Verdict: OSM wrongly extended, medium.** Split w75149833 at the corner (-89.35341, 48.36561) and name the E–W ~93 m "Fortuna Drive". The 20 m Baccus stub south may also be missing; check imagery. Check whether Fortuna is a signed public street or a condo lane, given the Address Only points.

### St. Patrick's Square → Red River Road / New Street (run 204)
**What the City has.** The City network uses ST. PATRICK'S SQ for two things:
- 5 MAJOR ARTERIAL segments along Red River Rd between Waverly St and High St. Their ranges have the right side 436–486, evens.
- 2 LOCAL ROAD segments (170 m) on the south side of the square. One runs from the end of New St (-89.23061, 48.43696) to Rollins St; the other runs 59 m on west.

Red River Rd's own numbering stops at 420 and resumes at 487.

**City addresses (18), split by parity:**
- The evens, 430–486 (9), face the arterial from its north side.
- The odds, 439–477 (9), sit on the local road south of the square.

**What OSM has.**
- The arterial is "Red River Road" (secondary, CanVec).
- w75163773 "New Street" (198 m) runs from Ambrose St north, then bends NW along the square's south side to Rollins. That covers the City's 87 m New St plus its 111 m St. Patrick's Sq local piece. Its 2022 edits were geometry only.
- The City's 59 m piece west of Rollins exists in OSM only as a footway or not at all.
- OSM addresses include CanVec range endpoints Red River Road 430/450/456/458/466/472/486. Five of these (430, 450, 466, 472, 486) are now City St. Patrick's Square numbers; 456 and 458 aren't City numbers.

**Verdict: OSM wrongly extended (New Street) plus check the sign, medium-low.**
- Split w75163773 at (-89.23061, 48.43696) and name the north ~110 m "St. Patrick's Square". That gives the 9 odd addresses a matching street.
- Keep "Red River Road" on the secondary arterial unless a sign says otherwise. The even addresses can still carry `addr:street=St. Patrick's Square` once the named piece exists 40–60 m away.
- Check whether the stretch west of Rollins is a road.
- Expect the CanVec Red River Road endpoints to sit near the new points under the old name.

### Tarbutt Street North → Tarbutt Street (run 222)
- **City:** TARBUTT ST N has two segments: 101–148 just north of Victoria Ave, and 301–598 further north. TARBUTT ST S has 151–298 and 600–1499. **The N and S ranges don't overlap, and no 300 exists on the S side,** so mapping N onto the plain name merges nothing. The single address is 300 (City Owned), 46 m east of the line.
- **OSM:** w75290008 and w75286023 "Tarbutt Street", CanVec, with geometry edits only. CanVec addresses 417 and 505 "Tarbutt Street" sit on the north part.
- **Caveat:** OSM uses North/South on every neighbouring Fort William street (Brodie, Archibald, May, Vickers, Syndicate). Plain Tarbutt is the outlier, so the City's N/S may well be right on the ground.
- **Verdict: OSM right (override), medium,** for consistency with the 2026-12-18 decision `TARBUTT ST S = Tarbutt Street`. If that decision is ever revisited, revisit this one with it.

## What I couldn't settle
- **Signs.** No local source in reach settles Twin City Crossroad(s), Shipyard Drive/Road, Blaquier Avenue/Street or Brannan/Brannon. They need a sign.
- **Fieldstone Place.** Where it starts depends on whether you trust the City network (South Creek) or the City address points (Summerhill).
- **St. Patrick's Square.** Whether the arterial frontage is itself signed St. Patrick's Square, and whether the 59 m piece west of Rollins is a road.
- **Southcliff/Southridge.** A 2009-to-now rename vs a CanVec error can't be told apart from data. Either way the City's current name stands.
- **Tuscany stub, redacted v4.** What it changed is unknowable.
- **Spur lengths.** Oak Place and Aquamarine Court come from the City's 24–27 m lines. Imagery should confirm them.
