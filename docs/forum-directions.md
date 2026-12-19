## Thunder Bay import: street names with a direction (East/West/North/South)

The City's address data has 108 street names that end in a direction, covering
10,152 addresses. **103 of them are spelled the same as the road in OSM**
(Arthur Street West, Victoria Avenue East, High Street North and so on), and
those go in exactly as the City writes them.

The rule for the rest: **a street split into two halves carries the direction
on both halves or on neither**, never one plain half and one directional half.
Where only one half exists, or the halves don't need telling apart, OSM's plain
road name is kept. The table also covers streets the City names consistently
but where OSM's own road names were mixed.

The road renames below follow the City's street lines and address data; we
checked the street signs only where they were in doubt.

| Street | City has | OSM roads had | We use | Why |
|---|---|---|---|---|
| Empire Avenue | East 170, West 3 | plain, plus a 50 m "Empire Avenue West" | **East and West** | Number 234 exists on both halves, so plain would make two identical addresses. 15 plain road ways were renamed to Empire Avenue East |
| Redwood Avenue | East 18, West 182 | plain, plus "Redwood Avenue East" | **East and West** | OSM already had East, so the plain half becomes West (13 ways renamed) |
| Tarbutt Street | North 1, South 46 | plain only | **plain on both** | The numbers don't overlap and OSM's road was plain from end to end |
| Parkway Drive | West 65, no East | plain | **plain** | Not a pair: there is no East to tell it apart from |
| Ford Street | North 39, South 42 | North, South, plus a plain stretch on the South half | **North and South** | 6 plain ways were renamed to Ford Street South |
| Lillie Street | North 5, South 11 | North, South, plus a plain stretch on the South half | **North and South** | 1 way gets renamed to Lillie Street South |
| Riverview Drive | East 7, West 90 | East, West, plus a plain stretch on the West half | **East and West** | 2 ways were renamed to Riverview Drive West |
| Atlantic Avenue | plain only, 26 | plain, plus a 170 m "Atlantic Avenue West" | **plain** | The City has one Atlantic Avenue; 2 ways were renamed to plain |
| Balmoral Street | plain only, 95 | plain, South, North, plain, North in five stretches | **plain** | The City has one Balmoral Street, numbered 110–1600 straight through. 31 North/South ways were renamed |

Existing OSM addresses on these streets (mostly the 2010 CanVec range
endpoints, two schools and six building nodes) were given the same name as their half of the road: 158
`addr:street` changes, decided by the nearest City street line. Five CanVec
points on Redwood said "West" but sit on the East half with East numbers; they
become Redwood Avenue East.

How it's done: the import tool keeps a per-city table of street-name overrides
(here Tarbutt and Parkway go plain), and the road and existing-address renames
went in as one changeset per street, each saying why (uploaded 2026-12-19). If a street sign says otherwise, both are
easy to change before upload.
