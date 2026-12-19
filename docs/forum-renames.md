## Thunder Bay: street renames made before the address import (2026-12-19)

Rule: a street split into two halves carries the direction on both halves or on neither. Each street went in as its own changeset; the City of Thunder Bay street network and address points were the source.

| Street | Renamed | Example section | Changeset | Why |
|---|---|---|---|---|
| Empire Avenue | Empire Avenue → **Empire Avenue East** (15 ways) | [way 75146778](https://www.openstreetmap.org/way/75146778) | [193493381](https://www.openstreetmap.org/changeset/193493381) | The City names the halves East and West, OSM already had Empire Avenue West, and 234 exists on both halves |
| Redwood Avenue | Redwood Avenue → **Redwood Avenue West** (13 ways) | [way 75285977](https://www.openstreetmap.org/way/75285977) | [193493371](https://www.openstreetmap.org/changeset/193493371) | The City names the halves East and West, and OSM already had Redwood Avenue East |
| Ford Street | Ford Street → **Ford Street South** (6 ways) | [way 75151086](https://www.openstreetmap.org/way/75151086) | [193493349](https://www.openstreetmap.org/changeset/193493349) | A plain stretch between OSM's Ford Street North and South, on the City's Ford Street South |
| Lillie Street | Lillie Street → **Lillie Street South** (1 way) | [way 75149314](https://www.openstreetmap.org/way/75149314) | [193493307](https://www.openstreetmap.org/changeset/193493307) | A plain stretch on the City's Lillie Street South |
| Riverview Drive | Riverview Drive → **Riverview Drive West** (2 ways) | [way 75286345](https://www.openstreetmap.org/way/75286345) | [193493301](https://www.openstreetmap.org/changeset/193493301) | A plain stretch on the City's Riverview Drive West |
| Atlantic Avenue | Atlantic Avenue West → **Atlantic Avenue** (2 ways) | [way 75151617](https://www.openstreetmap.org/way/75151617) | [193493283](https://www.openstreetmap.org/changeset/193493283) | The City has one Atlantic Avenue, with no East or West |
| Balmoral Street | Balmoral Street North / South → **Balmoral Street** (31 ways) | [way 75286017](https://www.openstreetmap.org/way/75286017) | [193493272](https://www.openstreetmap.org/changeset/193493272) | The City has one Balmoral Street, numbered 110–1600 with no direction; OSM alternated plain, South and North |

Existing addresses on each street (mostly CanVec range endpoints) were given the name of their half in the same changeset: 158 `addr:street` changes in all.
