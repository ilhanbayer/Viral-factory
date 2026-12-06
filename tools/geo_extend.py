"""6 Ara: harita ülke setini genişlet (Avrupa, Orta Doğu, Afrika Boynuzu, Kafkasya, Orta Asya).
Actions'ta her üretimden önce çalışır (ağ var); mevcut ülkelere dokunmaz, eksikleri ekler.
Ağ yoksa sessizce çıkar: harita eski ülke setiyle çizilmeye devam eder."""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
P = "assets/geo/countries.json"
WANT = {"Yemen": "YE", "Ethiopia": "ET", "Eritrea": "ER", "Somalia": "SO", "Djibouti": "DJ", "Sudan": "SD", "Oman": "OM",
        "United Arab Emirates": "AE", "Qatar": "QA", "Kuwait": "KW", "Bahrain": "BH", "Austria": "AT", "Germany": "DE",
        "Netherlands": "NL", "Belgium": "BE", "France": "FR", "Switzerland": "CH", "Hungary": "HU", "Slovakia": "SK",
        "Czechia": "CZ", "Poland": "PL", "Slovenia": "SI", "Croatia": "HR", "Bosnia and Herz.": "BA", "Montenegro": "ME",
        "Kosovo": "XK", "Spain": "ES", "Portugal": "PT", "United Kingdom": "GB", "Ireland": "IE", "Denmark": "DK",
        "Belarus": "BY", "Lithuania": "LT", "Latvia": "LV", "Algeria": "DZ", "Morocco": "MA", "Malta": "MT",
        "Turkmenistan": "TM", "Uzbekistan": "UZ", "Kazakhstan": "KZ", "Kyrgyzstan": "KG", "Tajikistan": "TJ",
        "Afghanistan": "AF", "Pakistan": "PK", "Chad": "TD", "Niger": "NE", "Luxembourg": "LU"}
def simp(ring, tol):
    out = [ring[0]]
    for p in ring[1:]:
        if abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) >= tol:
            out.append(p)
    return [[round(x, 3), round(y, 3)] for x, y in out]
def rings(g):
    return [g["coordinates"][0]] if g["type"] == "Polygon" else [poly[0] for poly in g["coordinates"]]
try:
    c = json.load(open(P))
    if all(v in c for v in WANT.values()):
        print("harita: ülke seti zaten geniş"); sys.exit(0)
    u = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson"
    ne = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "viral-factory/1.0"}), timeout=120).read())
    n0 = len(c)
    for f in ne["features"]:
        pr = f["properties"]
        for key in ("NAME", "NAME_LONG", "ADMIN"):
            code = WANT.get(pr.get(key))
            if code and code not in c:
                c[code] = [simp(r, 0.04) for r in rings(f["geometry"]) if len(r) > 8]
                break
    json.dump(c, open(P, "w"), separators=(",", ":"))
    print(f"harita: {len(c) - n0} ülke eklendi (toplam {len(c)})")
except Exception as e:
    print("harita: genişletilemedi", e)
