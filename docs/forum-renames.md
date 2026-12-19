## Thunder Bay: street renames made before the address import (2026-12-19)

Rule: a street split into two halves carries the direction on both halves or on neither. Each street went in as its own changeset; the City of Thunder Bay street network and address points were the source.

| Renamed | Why |
|---|---|
| [Empire Avenue](https://www.openstreetmap.org/way/75146778) → Empire Avenue East (15 ways) | The City names the halves East and West, OSM already had Empire Avenue West, and 234 exists on both halves |
| [Redwood Avenue](https://www.openstreetmap.org/way/75285977) → Redwood Avenue West (13 ways) | The City names the halves East and West, and OSM already had Redwood Avenue East |
| [Ford Street](https://www.openstreetmap.org/way/75151086) → Ford Street South (6 ways) | A plain stretch between OSM's Ford Street North and South, on the City's Ford Street South |
| [Lillie Street](https://www.openstreetmap.org/way/75149314) → Lillie Street South (1 way) | A plain stretch on the City's Lillie Street South |
| [Riverview Drive](https://www.openstreetmap.org/way/75286345) → Riverview Drive West (2 ways) | A plain stretch on the City's Riverview Drive West |
| [Atlantic Avenue West](https://www.openstreetmap.org/way/75151617) → Atlantic Avenue (2 ways) | The City has one Atlantic Avenue, with no East or West |
| [Balmoral Street North / South](https://www.openstreetmap.org/way/75286017) → Balmoral Street (31 ways) | The City has one Balmoral Street, numbered 110–1600 with no direction; OSM alternated plain, South and North |

Existing addresses on each street (mostly CanVec range endpoints) were given the name of their half in the same changeset: 158 `addr:street` changes in all.
