#!/usr/bin/env python3
"""cek_label_polity.py — gerbang L16 rev. 2026-12-09 (Opus, review revisi Song v2;
L16 map-timeline §0).

Label wajib PER FRAME, bukan per naskah. Sebuah polity wajib berlabel di frame
bila (a) ia ada di `polity_aktif` shot itu, atau (b) sebuah pointer/marker/tag/
kartu yang tampil di frame itu menamainya atau berada di wilayahnya. Polity
yang hanya disebut VO tanpa (a)/(b) TIDAK wajib berlabel.

- Tetap wajib (19): ke-14 polity non-event aktif (Almohad, Champagne,
  Toulouse, Ghurid, HRE, Khmer, France, Hungary, Jerusalem, Papal, Pisa,
  Venice, Bulgaria, Western Xia) + Latin Empire, Nicaean Empire, Empire of
  Trebizond, Despotate of Epirus (overlay M1) + Kingdom of Scotland (marker
  Norham).
- Dibebaskan (7): Abbasid, Castile, Georgia, Poland, Sicily, Mongol Empire,
  England (alias diarahkan ke Angevin Empire) — disebut di frame TIDAK BOLEH
  membuat cek ini gagal.
- Polity lain yang disebut di frame (di luar 19/7) dilaporkan sebagai TERBUKA
  (L16 harfiah mewajibkan label; Opus belum memasukkannya ke daftar) — tidak
  menggagalkan, supaya gerbang ini tidak meluas diam-diam.

"Berlabel" = label base peta event (daftar EVENTS render script) + label
dinamis, bila ada manifestnya (env MC_LABEL_DINAMIS: berkas JSON berisi daftar
nama kanonik polity yang sudah punya label dinamis; bila berkas tidak ada,
dianggap belum ada label dinamis sama sekali).

Yang dihitung sebagai "disebut di frame": polity_aktif tiap shot; teks baris +
subtitle shot itu; judul/teks kartu panel; ticker; teks rel; label_layar;
lokasi marker (aktif + lampau); overlay M1 yang menyala di shot itu.
Field mesin shot plan (peta k, border_tampak, daftar tampil) TIDAK dihitung
sebagai disebut — polity yang hanya muncul di sana bukan GAGAL.

REVISI 2026-12-09 (Opus review ulang shot plan, Berat 1) — gerbang PER (shot, polity):
- Bila MC_LABEL_DINAMIS diset, berkas `label_dinamis_detail.json` (sebelah
  `label_dinamis.json`, atau env MC_LABEL_DINAMIS_DETAIL) WAJIB ada dan dibaca:
  (1) GAGAL bila `shot_plan_sha256` di manifest != sha256 shot_plan.json
      sekarang (manifest basi sesudah plan dibangun ulang);
  (2) tiap pasangan (shot, polity) wajib yang disebut di frame HARUS punya entri
      di manifest untuk shot itu (bukan sekadar nama ada di daftar global) —
      GAGAL bila tidak;
  (3) GAGAL bila ada entri tampil yang PUSATNYA di luar poligon 1204 polity itu
      (point-in-polygon di ruang px base, dihitung ULANG di sini dari
      cliopatria.geojson + sidecar proyeksi — tidak percaya flag manifest);
  (4) GAGAL bila `font_px_base` < 44 (Opus B2) atau geser > 0,5x tinggi huruf;
  (5) entri M1 (Latin/Nicaea/Trebizond/Epirus) `tampil: false` = TERTUNDA
      (Opus B4: label M1 sembunyi sampai overlay M1 berpartisi dirender):
      dilaporkan terpisah, TIDAK menggagalkan kecuali env MC_M1_KETAT=1.
Jalankan dari mana saja (default path absolut, bisa dioverride env):
  python3 <path>/cek_label_polity.py
Keluar 0 bila semua polity wajib L16 yang disebut di frame sudah berlabel,
1 bila ada yang belum.
"""
import hashlib
import json
import math
import os
import re
import sys
import unicodedata

PROD = os.environ.get("MC_PROD", os.path.join(os.getcwd(), "..", "produksi-1204"))
NASKAH = os.environ.get("MC_NASKAH", os.path.join(PROD, "naskah", "naskah-1204-v3.3-susun-ulang.md"))
SHOTPLAN = os.environ.get("MC_SHOTPLAN", os.path.join(PROD, "shot_plan.json"))
TEKS_PANEL = os.environ.get("MC_TEKS_PANEL", os.path.join(PROD, "teks-panel.json"))
RENDER = os.environ.get("MC_RENDER", os.path.join(PROD, "peta", "render_peta_dunia_1204_v4.py"))
LABEL_DINAMIS = os.environ.get("MC_LABEL_DINAMIS", "")
LABEL_DETAIL = os.environ.get("MC_LABEL_DINAMIS_DETAIL", "")
CLIOPATRIA = os.environ.get("MC_CLIOPATRIA", os.path.join(PROD, "peta", "cliopatria.geojson"))
WORK = os.environ.get("MC_WORK", os.getcwd())
PROJ_SIDECAR = os.environ.get("MC_PROJ", os.path.join(WORK, "img", "base4k.proj.json"))
M1_KETAT = os.environ.get("MC_M1_KETAT", "") == "1"
FONT_PX_MIN = 44
YEAR = 1204

# Kunci EVENTS render script -> nama polity Cliopatria yang digambar labelnya
# (data-peta.md §2: kedelapan polity ber-event cocok nama + point-in-polygon).
EVENTS_KEY2NAME = {
    "Byzantine": "Byzantine Empire",
    "Champa": "Chámpa",
    "Great Jin": "Great Jin",
    "Khwarezmid": "Khwarezmid Empire",
    "Sena": "Sena Dynasty",
    "Angevin": "Angevin Empire",
    "Ayyubid": "Ayyubid Sultanate",
    "Song": "Southern Song",
}

# L16 rev. 2026-12-09 — 19 tetap wajib (nama kanonik).
WAJIB_19 = {
    "Almohad Caliphate", "County of Champagne", "County of Toulouse",
    "Ghurid Dynasty", "Holy Roman Empire", "Khmer Empire",
    "Kingdom of France", "Kingdom of Hungary", "Kingdom of Jerusalem",
    "Papal States", "Republic of Pisa", "Republic of Venice",
    "Second Bulgarian Empire", "Western Xia",
    "Latin Empire", "Nicaean Empire", "Empire of Trebizond",
    "Despotate of Epirus", "Kingdom of Scotland",
}

# L16 rev. 2026-12-09 — 7 dibebaskan (disebut di frame pun tidak menggagalkan).
BEBAS_7 = {
    "Abbasid Caliphate", "Kingdom of Castile", "Kingdom of Georgia",
    "Kingdom of Poland", "Kingdom of Sicily", "Mongol Empire",
    "Kingdom of England",
}

# Polity pecahan Bizantium yang tampil lewat overlay M1 (tanpa poligon sendiri
# di snapshot 1204; L16: dilabel lewat overlay-nya).
M1_POLITY = {"Latin Empire", "Nicaean Empire", "Empire of Trebizond", "Despotate of Epirus"}

# Kanonik -> alias (huruf kecil; dicocokkan batas kata, case-insensitive).
# Kota/tempat dipetakan ke polity yang menaunginya di 1204 (bukan polity sendiri).
# Tambahan rev. 2026-12-09 (Opus B1): "norham" -> Scotland, "arta" -> Epirus.
ALIAS = {
    "Southern Song": ["southern song", "song china", "song dynasty", "song"],
    "Great Jin": ["great jin", "jin"],
    "Byzantine Empire": ["byzantine empire", "byzantium", "byzantine"],
    "Angevin Empire": ["angevin empire", "angevin", "normandy", "rouen"],
    "Ayyubid Sultanate": ["ayyubid sultanate", "ayyubid", "egypt", "fustat", "cairo"],
    "Khwarezmid Empire": ["khwarezmid empire", "khwarezmid", "khwarazmian", "khwarezm", "andkhud", "oxus"],
    "Sena Dynasty": ["sena dynasty", "sena", "bengal", "nadia"],
    "Chámpa": ["champa", "chàmpa"],
    "Republic of Venice": ["republic of venice", "venice"],
    "Kingdom of France": ["kingdom of france", "france", "paris"],
    "Kingdom of England": ["kingdom of england", "england", "london"],
    "Holy Roman Empire": ["holy roman empire"],
    "Kingdom of Jerusalem": ["kingdom of jerusalem", "jerusalem"],
    "Kingdom of Hungary": ["kingdom of hungary", "hungary"],
    "Kingdom of Sicily": ["kingdom of sicily", "sicily"],
    "Kingdom of Georgia": ["kingdom of georgia", "georgia"],
    "Sultanate of Rum": ["sultanate of rum", "rum"],
    "Second Bulgarian Empire": ["second bulgarian empire", "bulgaria"],
    "Latin Empire": ["latin empire"],
    "Ghurid Dynasty": ["ghurid dynasty", "ghurid", "delhi", "lahore"],
    "Western Xia": ["western xia"],
    "Kingdom of Dali": ["kingdom of dali", "dali"],
    "Goryeo": ["goryeo"],
    "Almohad Caliphate": ["almohad caliphate", "almohad"],
    "Abbasid Caliphate": ["abbasid caliphate", "abbasid", "baghdad"],
    "Papal States": ["papal states", "rome"],
    "County of Toulouse": ["county of toulouse", "toulouse"],
    "County of Champagne": ["county of champagne", "champagne"],
    "Republic of Pisa": ["republic of pisa", "pisa"],
    "Republic of Genoa": ["republic of genoa", "genoa"],
    "Kingdom of Denmark": ["kingdom of denmark", "denmark"],
    "Kingdom of Norway": ["kingdom of norway", "norway"],
    "Kingdom of Sweden": ["kingdom of sweden", "sweden"],
    "Kingdom of Scotland": ["kingdom of scotland", "scotland", "norham"],
    "Kingdom of Castile": ["kingdom of castile", "castile"],
    "Kingdom of Aragon": ["kingdom of aragon", "aragon"],
    "Kingdom of Portugal": ["kingdom of portugal", "portugal"],
    "Khmer Empire": ["khmer empire", "khmer"],
    "Pagan Kingdom": ["pagan kingdom", "pagan"],
    "Mongol Empire": ["mongol empire", "mongol"],
    "Kievan Rus'": ["kievan rus", "kiev"],
    "Nicaean Empire": ["nicaean empire", "nicaea"],
    "Empire of Trebizond": ["empire of trebizond", "trebizond"],
    "Despotate of Epirus": ["despotate of epirus", "epirus", "arta"],
    "Duchy of Normandy": ["duchy of normandy"],
    "Kingdom of Poland": ["kingdom of poland", "poland"],
    "Principality of Antioch": ["principality of antioch", "antioch"],
    "County of Tripoli": ["county of tripoli", "tripoli"],
}

# Kunci string di shot plan yang tampil di layar (narasi/subtitle/kartu/rel/label).
KUNCI_LAYAR = {"teks", "judul", "ticker", "label_layar", "lokasi"}


def norm(s):
    """Normalisasi untuk perbandingan: huruf kecil, tanpa aksen."""
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower().strip()


def slug2name(slug):
    """'southern-song' -> 'Southern Song' (kecuali ada di ALIAS)."""
    if norm(slug) == "kingdom-of-alba":
        # Marker Norham -> kingdom-of-alba; L16: label bertuliskan "Scotland".
        return "Kingdom of Scotland"
    title = slug.replace("-", " ").title()
    for kanonik in ALIAS:
        if norm(kanonik) == norm(title):
            return kanonik
    if norm(title) == "champa":
        return "Chámpa"
    return title


def label_berlabel():
    """Daftar polity berlabel: parse kunci EVENTS dari render script."""
    try:
        src = open(RENDER, encoding="utf-8").read()
    except OSError as e:
        print(f"PERINGATAN: render script tidak terbaca ({e}) — pakai daftar baku 8.")
        return set(EVENTS_KEY2NAME.values())
    m = re.search(r"EVENTS = \[(.*?)\n\]", src, re.S)
    if not m:
        print("PERINGATAN: blok EVENTS tidak ditemukan — pakai daftar baku 8.")
        return set(EVENTS_KEY2NAME.values())
    keys = re.findall(r'\(\s*"([^"]+)"', m.group(1))
    return {EVENTS_KEY2NAME.get(k, k) for k in keys}


def label_dinamis():
    """Daftar polity berlabel dinamis dari manifest (env MC_LABEL_DINAMIS).

    Berkas JSON berisi daftar nama kanonik; bila env kosong / berkas tidak
    ada, dianggap belum ada label dinamis sama sekali.
    """
    if not LABEL_DINAMIS:
        return set()
    try:
        data = json.load(open(LABEL_DINAMIS, encoding="utf-8"))
        return {str(n) for n in data} if isinstance(data, list) else set()
    except (OSError, ValueError) as e:
        print(f"PERINGATAN: manifest label dinamis tidak terbaca ({e}) — dianggap kosong.")
        return set()


def cari_alias(teks, sumber, shot_id, disebut):
    """Cocokkan semua alias di satu teks; catat kanonik -> {(shot_id, sumber)}."""
    for kanonik, aliases in ALIAS.items():
        for a in aliases:
            if re.search(r"\b" + re.escape(a) + r"\b", teks, re.I):
                disebut.setdefault(kanonik, set()).add((shot_id, sumber))
                break


def kumpulkan_layar(sh):
    """Ambil semua string layar dari satu shot (tanpa polity_aktif)."""
    out = []
    stack = [(sh, "shot")]
    while stack:
        o, path = stack.pop()
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "polity_aktif":
                    continue
                elif k in KUNCI_LAYAR and isinstance(v, str):
                    out.append((path + "." + k, v))
                elif k in KUNCI_LAYAR and isinstance(v, list):
                    for i, item in enumerate(v):
                        if isinstance(item, str):
                            out.append((f"{path}.{k}[{i}]", item))
                        else:
                            stack.append((item, f"{path}.{k}[{i}]"))
                else:
                    stack.append((v, path + "." + k))
        elif isinstance(o, list):
            for i, v in enumerate(o):
                stack.append((v, f"{path}[{i}]"))
    return out


def _proj_base(lon, lat, sc):
    a = min(abs(lat), 90.0)
    i = min(int(a // 5), 17)
    f = (a - i * 5) / 5.0
    rx = sc["RX"][i] * (1 - f) + sc["RX"][i + 1] * f
    ry = sc["RY"][i] * (1 - f) + sc["RY"][i + 1] * f
    x = sc["cx"] + 0.8487 * math.radians(lon) * rx * sc["SCALE_base"]
    y = sc["cy"] - 1.3523 * ry * sc["SCALE_base"] * (1 if lat >= 0 else -1)
    return x, y


def _poligon_px(nama_geo, geo, sc):
    out = []
    for f in geo["features"]:
        pr = f["properties"]
        if pr["Name"] != nama_geo or nama_geo.startswith("("):
            continue
        if not (pr["FromYear"] <= YEAR <= pr["ToYear"]):
            continue
        g = f["geometry"]
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for poly in polys:
            out.append([[_proj_base(lo, la, sc) for lo, la in ring] for ring in poly])
    return out


def _pip_px(x, y, pp):
    inside = False
    for poly in pp:
        for ring in poly:
            n = len(ring)
            j = n - 1
            for i in range(n):
                xi, yi = ring[i]
                xj, yj = ring[j]
                if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
                    inside = not inside
                j = i
    return inside


def cek_manifest_per_shot(disebut, shotplan_path):
    """Gerbang per (shot, polity) atas label_dinamis_detail.json (lihat docstring).
    Return (daftar_gagal, jumlah_tertunda_M1)."""
    gagal = []
    detail_path = LABEL_DETAIL or os.path.join(os.path.dirname(LABEL_DINAMIS), "label_dinamis_detail.json")
    try:
        det = json.load(open(detail_path, encoding="utf-8"))
    except (OSError, ValueError) as e:
        return [f"label_dinamis_detail.json tidak terbaca ({detail_path}: {e}) — gerbang per (shot, polity) tidak bisa jalan"], 0
    # (1) hash plan
    sha_plan = hashlib.sha256(open(shotplan_path, "rb").read()).hexdigest()
    sha_man = det.get("shot_plan_sha256")
    if sha_man != sha_plan:
        gagal.append(f"manifest BASI: shot_plan_sha256 manifest={str(sha_man)[:12]}… != plan sekarang={sha_plan[:12]}… "
                     "(jalankan ulang bangun_manifest_label.py sesudah plan dibangun ulang)")
    # (4) font + geser
    font_px = det.get("font_px_base", 0)
    if font_px < FONT_PX_MIN:
        gagal.append(f"font_px_base {font_px} < {FONT_PX_MIN} (Opus B2: em 13 px @720p)")
    entri = {(e["shot"], e["polity"]): e for e in det.get("entri", [])}
    for e in entri.values():
        g = e.get("digeser_px")
        if g and math.hypot(g["dx_px"], g["dy_px"]) > 0.5 * font_px + 0.2:
            gagal.append(f"{e['shot']} {e['polity']}: geser {math.hypot(g['dx_px'], g['dy_px']):.1f} px > 0,5x tinggi huruf")
    # (2) tiap pasangan wajib (shot, polity)
    tertunda = 0
    tanpa_entri = []
    for n in sorted(WAJIB_19, key=norm):
        for sid in sorted({sid for sid, _ in disebut.get(n, set())}):
            e = entri.get((sid, n))
            if e is None:
                tanpa_entri.append((sid, n))
            elif not e.get("tampil", True):
                tertunda += 1
    if tanpa_entri:
        contoh = ", ".join(f"{a}/{b}" for a, b in tanpa_entri[:6])
        gagal.append(f"{len(tanpa_entri)} pasangan (shot, polity) wajib TANPA entri manifest: {contoh}"
                     f"{'…' if len(tanpa_entri) > 6 else ''}")
    # (3) pusat di dalam poligon (dihitung ulang, independen dari flag manifest)
    try:
        geo = json.load(open(CLIOPATRIA, encoding="utf-8"))
        sc = json.load(open(PROJ_SIDECAR, encoding="utf-8"))
    except (OSError, ValueError) as ex:
        gagal.append(f"cliopatria/sidecar proyeksi tidak terbaca ({ex}) — cek pusat-di-poligon tidak bisa jalan")
        return gagal, tertunda
    cache, luar = {}, []
    for (sid, nama), e in sorted(entri.items()):
        if not e.get("tampil", True):
            continue
        nama_geo = "Kingdom of Alba" if nama == "Kingdom of Scotland" else nama
        if nama_geo not in cache:
            cache[nama_geo] = _poligon_px(nama_geo, geo, sc)
        pp = cache[nama_geo]
        if not pp:
            gagal.append(f"{sid} {nama}: poligon 1204 {nama_geo!r} tidak ditemukan di cliopatria")
            continue
        if not _pip_px(e["x"], e["y"], pp):
            luar.append((sid, nama, e["x"], e["y"]))
    if luar:
        contoh = "; ".join(f"{a} {b} ({x},{y})" for a, b, x, y in luar[:5])
        gagal.append(f"{len(luar)} entri berpusat DI LUAR poligon polity sendiri: {contoh}{'…' if len(luar) > 5 else ''}")
    return gagal, tertunda


def main():
    berlabel = label_berlabel()
    dinamis = label_dinamis()
    berlabel_n = {norm(n) for n in berlabel} | {norm(n) for n in dinamis}
    print(f"Polity berlabel di peta dasar ({len(berlabel)}): {', '.join(sorted(berlabel))}")
    if dinamis:
        print(f"Polity berlabel dinamis ({len(dinamis)}): {', '.join(sorted(dinamis))}")
    else:
        print("Label dinamis: belum ada manifest (MC_LABEL_DINAMIS tidak diset) — 0 polity.")

    sp = json.load(open(SHOTPLAN, encoding="utf-8"))
    shots = sp.get("shots", [])

    # event id -> shot ids (untuk mengaitkan teks-panel.json per shot).
    ev_ke_shot = {}
    for sh in shots:
        ev = (sh.get("event") or {}).get("id") or (sh.get("mt") or {}).get("event")
        if ev:
            ev_ke_shot.setdefault(ev, []).append(sh.get("id", "?"))
    try:
        tp = json.load(open(TEKS_PANEL, encoding="utf-8"))
    except OSError as e:
        print(f"PERINGATAN: teks-panel.json tidak terbaca ({e}) — dilewati.")
        tp = {}

    # --- disebut di frame, PER SHOT (L16 rev. 2026-12-09) ---
    disebut = {}  # kanonik -> {(shot_id, sumber)}
    for sh in shots:
        sid = sh.get("id", "?")
        mt = sh.get("mt") or {}
        # (a) polity_aktif shot itu.
        for slug in mt.get("polity_aktif") or []:
            disebut.setdefault(slug2name(slug), set()).add((sid, "polity_aktif"))
        # (b) string layar shot itu (narasi/subtitle/kartu/ticker/rel/marker).
        for sumber, teks in kumpulkan_layar(sh):
            if teks:
                cari_alias(teks, sumber, sid, disebut)
        # Kartu panel dari teks-panel.json untuk event shot ini.
        ev = (sh.get("event") or {}).get("id") or mt.get("event")
        if ev and ev in tp:
            entri = tp[ev]
            for k in ("judul", "teks"):
                if isinstance(entri.get(k), str):
                    cari_alias(entri[k], f"teks-panel {ev}.{k}", sid, disebut)
        # Overlay M1 menyala -> keempat polity pecahan tampil di frame.
        if mt.get("m1_m2") == "M1":
            for p in M1_POLITY:
                disebut.setdefault(p, set()).add((sid, "overlay M1"))

    def laporkan(nama_set, judul, gagal_bila_belum):
        disebut_set = {n for n in nama_set if n in disebut}
        belum = [n for n in sorted(disebut_set, key=norm) if norm(n) not in berlabel_n]
        sudah = [n for n in sorted(disebut_set, key=norm) if norm(n) in berlabel_n]
        tak_disebut = [n for n in sorted(nama_set, key=norm) if n not in disebut]
        print(f"{judul} ({len(nama_set)}):")
        print(f"  Disebut di frame: {len(disebut_set)} polity, "
              f"tidak disebut di frame mana pun: {len(tak_disebut)}"
              + (f" ({', '.join(tak_disebut)})" if tak_disebut else ""))
        print(f"  Sudah berlabel ({len(sudah)}): {', '.join(sudah) if sudah else '-'}")
        if belum:
            print(f"  BELUM berlabel ({len(belum)}):")
            for n in belum:
                ids = sorted({sid for sid, _ in disebut[n]})
                print(f"    - {n}  (disebut di {len(ids)} shot: {', '.join(ids[:8])}"
                      f"{'…' if len(ids) > 8 else ''})")
        else:
            print("  BELUM berlabel (0).")
        return belum if gagal_bila_belum else []

    print()
    # Polity M1 yang manifest-nya menyatakan TERTUNDA (tampil:false, Opus B4) tidak
    # digagalkan oleh daftar global; dilaporkan lewat gerbang per (shot, polity).
    m1_tertunda_names = set()
    if LABEL_DINAMIS:
        try:
            _det = json.load(open(LABEL_DETAIL or os.path.join(os.path.dirname(LABEL_DINAMIS),
                                  "label_dinamis_detail.json"), encoding="utf-8"))
            m1_tertunda_names = {e["polity"] for e in _det.get("entri", [])
                                 if not e.get("tampil", True) and e["polity"] in M1_POLITY}
        except (OSError, ValueError):
            pass
    belum_wajib = laporkan(WAJIB_19, "Wajib L16 (19)", True)
    belum_wajib = [n for n in belum_wajib if n not in m1_tertunda_names]
    print()
    laporkan(BEBAS_7, "Dibebaskan L16 (7) — disebut pun tidak menggagalkan", False)
    print()
    lain = {n for n in disebut if n not in WAJIB_19 and n not in BEBAS_7}
    belum_lain = [n for n in sorted(lain, key=norm) if norm(n) not in berlabel_n]
    sudah_lain = [n for n in sorted(lain, key=norm) if norm(n) in berlabel_n]
    print(f"Lainnya disebut di frame, di luar daftar 19/7 ({len(lain)}):")
    print(f"  Sudah berlabel ({len(sudah_lain)}): {', '.join(sudah_lain) if sudah_lain else '-'}")
    if belum_lain:
        print(f"  BELUM berlabel ({len(belum_lain)}) — TERBUKA, tidak menggagalkan "
              "(L16 harfiah mewajibkan label; Opus belum memasukkannya ke daftar 19/7):")
        for n in belum_lain:
            ids = sorted({sid for sid, _ in disebut[n]})
            print(f"    - {n}  (disebut di {len(ids)} shot: {', '.join(ids[:8])}"
                  f"{'…' if len(ids) > 8 else ''})")
    else:
        print("  BELUM berlabel (0).")
    print()
    gagal_manifest, tertunda = [], 0
    if LABEL_DINAMIS:
        gagal_manifest, tertunda = cek_manifest_per_shot(disebut, SHOTPLAN)
        print(f"Gerbang per (shot, polity) atas label_dinamis_detail.json: "
              f"{'GAGAL ' + str(len(gagal_manifest)) + ' butir' if gagal_manifest else 'LULUS'}; "
              f"label M1 TERTUNDA (Opus B4, tersembunyi sampai overlay M1 berpartisi): {tertunda} pasangan (shot, polity)")
        for g in gagal_manifest:
            print("  - GAGAL:", g)
        if tertunda and M1_KETAT:
            gagal_manifest.append(f"{tertunda} pasangan M1 tertunda dan MC_M1_KETAT=1")
        print()
    if gagal_manifest:
        print("CEK_LABEL_POLITY: GAGAL — manifest label dinamis tidak lolos gerbang per (shot, polity) (lihat di atas).")
        return 1
    if belum_wajib:
        print("CEK_LABEL_POLITY: GAGAL — polity wajib L16 di atas disebut di frame "
              "tapi belum berlabel (label dinamisnya belum ada).")
        return 1
    print("CEK_LABEL_POLITY: LULUS — semua polity wajib L16 yang disebut di frame "
          "sudah berlabel" + (f" (KECUALI {tertunda} pasangan label M1 TERTUNDA, Opus B4)." if tertunda else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
