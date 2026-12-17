"""Check the addr:street a run would upload against OSM's road names. Read-only.

The engine has no such check, and a MISSING candidate is auto-approved, so a
street spelled differently from its OSM road never shows up in review.

Run from the engine checkout, with its venv and T2_CITY_DIR set to this repo:

    .venv/Scripts/python.exe -X utf8 \
        ../thunder-bay-address-import/onboarding/street_name_check.py 125 143

Arguments: first and last run_id. Roads come from the shared store's latest
Ontario PBF.
"""
import collections
import json
import math
import os
import sqlite3
import sys
from pathlib import Path

import osmium

sys.path.insert(0, os.getcwd())
from t2 import config, osm_export  # noqa: E402

FAR_M = 150
first, last = int(sys.argv[1]), int(sys.argv[2])
cfg = config.load()
S, W, N, E = cfg.osm_city_bbox
store = Path(os.environ.get("OSM_DATA_DIR") or Path.home() / "Code/.osm-data") / "ontario"
pbf = store / json.loads((store / "latest.json").read_text(encoding="utf-8"))["file"]

conn = sqlite3.connect(f"file:{(cfg.data_dir / 'tool.db').as_posix()}?mode=ro", uri=True)
conn.row_factory = sqlite3.Row
streets = collections.defaultdict(list)
for r in conn.execute(
    "SELECT c.*, f.proposed_postcode, r.name AS run_name FROM candidates c "
    "JOIN conflation f USING (run_id, candidate_id) JOIN runs r USING (run_id) "
    "WHERE run_id BETWEEN ? AND ? AND stage IN ('APPROVED','REVIEW_PENDING','UPLOADED')",
    (first, last),
):
    tags = osm_export.build_tags(dict(r))
    streets[tags["addr:street"]].append(
        (r["lat"], r["lon"], tags["addr:housenumber"], r["run_name"], r["stage"]))

roads = collections.defaultdict(list)


class Roads(osmium.SimpleHandler):
    def way(self, w):
        if "name" not in w.tags:
            return
        pts = [(n.location.lat, n.location.lon) for n in w.nodes if n.location.valid()]
        if len(pts) > 1 and any(S <= a <= N and W <= b <= E for a, b in pts):
            roads[w.tags["name"]].append(pts)


Roads().apply_file(str(pbf), locations=True, filters=[
    osmium.filter.KeyFilter("highway").enable_for(osmium.osm.WAY)])

KY = 111320
KX = KY * math.cos(math.radians((S + N) / 2))


def _segment(p, a, b):
    ax, ay = (a[1] - p[1]) * KX, (a[0] - p[0]) * KY
    dx, dy = (b[1] - a[1]) * KX, (b[0] - a[0]) * KY
    sq = dx * dx + dy * dy
    t = max(0, min(1, -(ax * dx + ay * dy) / sq)) if sq else 0
    return math.hypot(ax + t * dx, ay + t * dy)


def dist(p, name):
    return min(_segment(p, a, b) for w in roads[name] for a, b in zip(w, w[1:]))


def nearest(p, k=2):
    best = sorted((dist(p, n), n) for n in roads)[:k]
    return ", ".join(f"{n} ({d:.0f} m)" for d, n in best)


total = sum(map(len, streets.values()))
print(f"{pbf.name}: {total} addresses on {len(streets)} streets")
print("\nNo OSM road of that name:")
affected = collections.Counter()
auto = count = 0
for name, pts in sorted(streets.items()):
    if name in roads:
        continue
    count += len(pts)
    auto += sum(p[4] == "APPROVED" for p in pts)
    affected.update(p[3] for p in pts)
    print(f"  {name}: {len(pts)}; nearest {nearest(pts[len(pts) // 2])}")
print(f"  = {count} addresses, {auto} of them approved without review")
for run, n in sorted(affected.items()):
    print(f"    {run}: {n}")
print(f"\nMore than {FAR_M} m from any OSM road of its own name:")
for name, pts in sorted(streets.items()):
    for p in pts if name in roads else ():
        d = dist(p, name)
        if d > FAR_M:
            print(f"  {p[2]} {name}: {d:.0f} m; nearest {nearest(p, 1)}; {p[3]}")
