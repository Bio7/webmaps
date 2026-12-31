#!/usr/bin/env python3
"""Checks the catalog: the fields of every map, unique ids, and that every WMS
answers a GetMap request with an image (a small area at the center of its
layer). Without arguments all maps, else the given ids.

Exit code 1 on a problem: a missing field, a duplicate id, a missing layer or a
GetMap answer that is not an image. A service that can't be reached (timeout,
connection refused, HTTP 5xx) is only a warning: some servers block or slow
down the runners of GitHub. On GitHub the results are also annotations."""
import json, os, socket, sys, time, urllib.error, urllib.request, urllib.parse, xml.etree.ElementTree as ET

GITHUB = os.environ.get("GITHUB_ACTIONS") == "true"


def note(kind, text):
    """Prints a result; on GitHub also as an annotation (error or warning)."""
    print(text, flush=True)
    if GITHUB and kind:
        print(f"::{kind}::{text}", flush=True)


def unreachable(e):
    """True for an error of the network or the server (not of the catalog)."""
    if isinstance(e, urllib.error.HTTPError):
        return e.code >= 500 or e.code in (403, 429)
    return isinstance(e, (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError))

FIELDS = ("id", "name", "region", "address", "attribution", "license", "licenseUrl", "zoom")
UA = {"User-Agent": "webmaps-check"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.headers.get("Content-Type", ""), r.read()

def local(tag):
    return tag.rsplit("}", 1)[-1]

def check_wms(address):
    base, _, query = address.partition("?")
    p = {k.upper(): v for k, v in urllib.parse.parse_qsl(query)}
    layer = p["LAYERS"]
    _, cap = get(f"{base}?SERVICE=WMS&REQUEST=GetCapabilities&VERSION=1.3.0")
    root = ET.fromstring(cap)
    box = None
    for el in root.iter():
        if local(el.tag) == "Layer" and any(local(c.tag) == "Name" and c.text == layer for c in el):
            for c in el:
                if local(c.tag) == "EX_GeographicBoundingBox":
                    v = {local(x.tag): float(x.text) for x in c}
                    box = (v["westBoundLongitude"], v["southBoundLatitude"], v["eastBoundLongitude"], v["northBoundLatitude"])
            break
    else:
        raise ValueError(f"layer {layer} not in the capabilities")
    if box is None:
        for el in root.iter():
            if local(el.tag) == "EX_GeographicBoundingBox":
                v = {local(x.tag): float(x.text) for x in el}
                box = (v["westBoundLongitude"], v["southBoundLatitude"], v["eastBoundLongitude"], v["northBoundLatitude"])
                break
    lon, lat = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    d = 0.003
    bbox = f"{lat - d},{lon - d},{lat + d},{lon + d}"  # EPSG:4326 in WMS 1.3.0: latitude first
    url = (f"{base}?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS={urllib.parse.quote(layer)}&STYLES=&CRS=EPSG:4326"
           f"&BBOX={bbox}&WIDTH=256&HEIGHT=256&FORMAT={urllib.parse.quote(p.get('FORMAT', 'image/png'))}")
    ctype, data = get(url)
    if not ctype.startswith("image/"):
        raise ValueError(f"GetMap gave {ctype}: {data[:160]!r}")
    return len(data)

def main(ids):
    cat = json.load(open("catalog.json", encoding="utf-8"))
    problems, seen = 0, set()
    for m in cat["maps"]:
        missing = [f for f in FIELDS if f not in m or m[f] in ("", None)]
        if missing or m["id"] in seen:
            note("error", f"FAIL {m.get('id')}: missing {missing}" if missing else f"FAIL {m['id']}: duplicate id")
            problems += 1
            continue
        seen.add(m["id"])
        if ids and m["id"] not in ids:
            continue
        if "SERVICE=WMS" not in m["address"].upper():
            print(f"skip {m['id']}: not a WMS")
            continue
        for attempt in range(2):
            try:
                note(None, f"ok   {m['id']}: {check_wms(m['address'])} bytes")
                break
            except Exception as e:
                if attempt == 0 and unreachable(e):
                    time.sleep(10)
                    continue
                if unreachable(e):
                    note("warning", f"unreachable {m['id']}: {e}")
                else:
                    note("error", f"FAIL {m['id']}: {e}")
                    problems += 1
                break
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    main(set(sys.argv[1:]))
