## Thunder Bay import: street names with a direction (East/West/North/South)

The City's address data has 108 street names that end in a direction, covering
10,152 addresses. **103 of them are spelled the same as the road in OSM**
(Arthur Street West, Victoria Avenue East, High Street North and so on), and
those go in exactly as the City writes them.

Five names differ: the City adds a direction that OSM's road doesn't carry. For
these we follow **OSM's road name**, except where dropping the direction would
make two addresses identical:

| City name | Addresses | OSM road | CanVec address points already in OSM | We use | Why |
|---|---|---|---|---|---|
| Empire Avenue East | 170 (110–561) | Empire Avenue | 58 say "Empire Avenue" | **Empire Avenue** | Road and existing points agree on the plain name |
| Empire Avenue West | 3 (218–252) | was unnamed; named Empire Avenue West | none | **Empire Avenue West** | 234 exists on both halves, so the plain name would give two "234 Empire Avenue" |
| Redwood Avenue West | 182 (101–672) | Redwood Avenue | 48 say "Redwood Avenue", 4 "Redwood Avenue West" | **Redwood Avenue** | Road and most points use the plain name |
| Redwood Avenue East | 18 (2609–2833) | Redwood Avenue East | 5, tagged "Redwood Avenue West" but with East numbers (a CanVec error) | **Redwood Avenue East** | OSM already has the road under this name |
| Parkway Drive West | 65 (370–561) | Parkway Drive | 13 say "Parkway Drive" | **Parkway Drive** | There is no Parkway Drive East, so the direction tells nothing apart |
| Tarbutt Street South | 46 (230–1412) | Tarbutt Street | 26 say "Tarbutt Street" | **Tarbutt Street** | Road and points use the plain name |
| Tarbutt Street North | 1 (300) | Tarbutt Street | none | **Tarbutt Street** | Same road; no 300 on the South side, so no duplicate |

The CanVec points are the address range endpoints from the 2010 CanVec import.
They follow OSM's road names, so the plain names have been in OSM for about 15
years without anyone changing them.

How it's done: the import tool has a per-city table of street-name overrides,
and these five map the City's name to OSM's. If someone finds a street sign
that says otherwise, it's a one-line change and those addresses get re-matched
before upload.
