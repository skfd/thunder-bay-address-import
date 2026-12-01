# Forum post: curiosities from the import (DRAFT, collecting)

Thread: <https://community.openstreetmap.org/t/thunder-bay-address-import-proposal-for-review/149917>.
A running list of odd things the import turns up, for one forum post later.
Add to it as tiles go up; post when it's worth reading. Delete this header
before posting.

---

## 652 Vickers Street North: an address on a row of trees

*Found 2026-12-01 in the pilot tile (`mckellar-sw-sw-ne`); uploaded as it
is, in [changeset 192690374](https://www.openstreetmap.org/changeset/192690374).*

The City's point for 652 Vickers St N sits at the south-east corner of
Vickers and Northern Avenue, on the strip of trees between the road and the
corner house. There's no building on it. The house on that corner is
910 Northern Avenue, in both the City's data and the old CanVec ranges.
Everything else agrees there's nothing at 652:
- CanVec's even range on that block runs 620 to 640.
- The City's own even numbers stop at 640, 50 m short of the corner.
- North of Northern the evens restart at 712.

What makes it different is a field the proposal never looked at. Every
other address in the tile is `REFNAME = ADDRESS-REGULAR`. 652 is
`ADDRESS-STREET-LANE`, `TYPE = City Owned`, with a parcel number of its own.
So the City gives an address to a piece of land it owns: road allowance, a
laneway, a boulevard.

It isn't a one-off. The City's layer has **64 `ADDRESS-STREET-LANE` rows,
all City-owned**, for example:
- 1918 James St S
- 300 Kingsway
- 90 Simpson St
- 2 Valhalla Inn Rd
- 719 and 722 Norah St S

It also has 2,245 `ADDRESS-ONLY` rows. Some street-lane addresses may be
real places, so they aren't dropped. Question for locals: do you know what
these are on the ground?
