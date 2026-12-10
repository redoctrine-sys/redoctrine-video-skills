#!/usr/bin/env python3
"""cek_rel.py — gerbang S8 (+ K3 butir 4, B3-b butir 5), review animatic 3 menit 2026-12-09
(map-collage-events §7 "Rel (rev. 2026-12-09)"; map-timeline §4 K2/K3/B3-b).

Perintah:
    python3 cek_rel.py --builder <modul_builder> --per-shot --rentang SH001-SH030

Membaca KEADAAN rel yang dipakai builder per frame sampel — baris yang benar-benar diserahkan ke
rail2.rail_fam() (dicatat oleh perekam Mesin di cek_leader.py), bukan piksel — beserta potongan
panel/kartu yang benar-benar ditempel di frame itu. Baris rel dipetakan ke event plan lewat
(event.rel.tanggal, event.rel.teks); baris yang tidak cocok dengan event mana pun = pointer
topik (mis. roll-call prolog). Strip aktif = baris terakhir (konvensi rail2.rail_fam).

Pelanggaran (GAGAL bila >= 1):
  (1) strip aktif != event panel/kartu yang sedang tampil (kartu pendamping dengan
      event.pendamping_dari dihitung sebagai event induknya; panel didahulukan dari kartu);
  (2) sesudah batas bab prolog (shot ber-bab selain HOOK/PROLOG): masih ada entri prolog di rel
      — pointer topik tanpa event, baris 'PROLOG', atau event yang shot pertamanya ber-bab
      PROLOG/HOOK (termasuk ev_001);
  (3) simbol node baris event != jenis marker peta event itu (mt.marker[0].jenis shot pertama
      event; tanpa marker = 'other' / titik krem);
  (4) baris event ber-`event.rel.kilas_balik: true` tanpa penanda kilas balik. Kontrak penanda
      (bentuk visual TERTUNDA keputusan Skipper, K3=C): baris rel membawa elemen ke-5+
      berupa string 'kilas_balik' atau dict {'kilas_balik': True};
  (5) pointer topik bertanggal (B3-b butir 5): baris yang bukan event (selain kepala 'PROLOG')
      dengan kolom tanggal tidak kosong.
Sampel: sampel B1-a (alpha penuh tag, tengah, akhir) + tiap panel masuk/keluar dan tiap kartu
masuk (+0,1 dtk) yang jatuh di shot itu.
--uji-negatif: baris aktif frame pertama yang menampilkan event diganti event lain -> harus GAGAL.
Keluar 0 LOLOS, 1 GAGAL, 2 tidak bisa jalan.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cek_leader as CL   # noqa: E402

BAB_PROLOG = ('HOOK', 'PROLOG')


class Rel:
    def __init__(self, mesin):
        self.m = mesin
        self.ev = {}            # id -> event dict (shot pertama)
        self.ev_shot = {}       # id -> shot pertama
        for sh in mesin.plan['shots']:
            e = sh.get('event')
            if e and e['id'] not in self.ev:
                self.ev[e['id']] = e
                self.ev_shot[e['id']] = sh
        self.kunci = {}
        for i, e in self.ev.items():
            if e.get('rel'):
                self.kunci.setdefault((e['rel'].get('tanggal'), e['rel'].get('teks')), i)
        self.panel_masuk = {p['ev']: p['masuk'] for p in getattr(mesin.B, 'PANELS', []) or []}

    def induk(self, ev):
        e = self.ev.get(ev) or {}
        return e.get('pendamping_dari') or ev

    def ev_baris(self, row):
        return self.kunci.get((row[0], row[1]))

    def jenis_marker(self, ev):
        mk = ((self.ev_shot[ev].get('mt') or {}).get('marker') or [])
        return mk[0].get('jenis', 'other') if mk else 'other'

    @staticmethod
    def penanda_kb(row):
        for x in row[4:]:
            if x == 'kilas_balik' or (isinstance(x, dict) and x.get('kilas_balik')):
                return True
        return False

    def tampil(self, ctx):
        """event panel (didahulukan) / kartu yang ditempel di frame ini."""
        panel = [r['g'][2] for r in ctx.rek if r['jenis'] == 'paste' and r['g']
                 and r['g'][0] in ('lukisan', 'panel', 'kliping', 'tag_panel') and r['a'] > 0]
        if panel:
            return max(set(panel), key=lambda e: self.panel_masuk.get(e, -1)), 'panel'
        kartu = [r['g'][2] for r in ctx.rek if r['jenis'] == 'paste' and r['g'] and r['g'][0] == 'kartu' and r['a'] > 0]
        if kartu and kartu[-1] in self.ev:
            return kartu[-1], 'kartu'
        return None, ('kartu ' + str(kartu[-1]) if kartu else 'tanpa kartu')

    def nilai(self, rows, tampil, bab):
        """Daftar pelanggaran untuk satu frame."""
        out = []
        if not rows:
            return out
        aktif = rows[-1]
        ev_aktif = self.ev_baris(aktif)
        if tampil[0] is not None:
            harap = self.induk(tampil[0])
            if ev_aktif != harap:
                out.append(f'(1) strip aktif "{aktif[0]} · {aktif[1]}" ({ev_aktif or "pointer topik"}) != '
                           f'event tampil {harap} lewat {tampil[1]}')
        pasca_prolog = bab not in BAB_PROLOG
        for row in rows:
            e = self.ev_baris(row)
            if pasca_prolog:
                if e is None:
                    out.append(f'(2) entri prolog/pointer "{row[0]} · {row[1]}" masih di rel bab {bab}')
                elif self.ev_shot[e].get('bab') in BAB_PROLOG:
                    out.append(f'(2) event prolog {e} "{row[0]} · {row[1]}" masih di rel bab {bab}')
            if e is not None:
                jm = self.jenis_marker(e)
                if row[3] != jm:
                    out.append(f'(3) node {e} "{row[1]}" bersimbol {row[3]} != marker peta {jm}')
                if (self.ev[e].get('rel') or {}).get('kilas_balik') and not self.penanda_kb(row):
                    out.append(f'(4) {e} "{row[1]}" kilas_balik tanpa penanda')
            elif row[1] != 'PROLOG' and str(row[0]).strip():
                out.append(f'(5) pointer topik "{row[1]}" bertanggal "{row[0]}"')
        return out


def sampel_tambahan(mesin, sh):
    out = []
    f0, f1 = mesin.rentang_frame(sh)
    for p in getattr(mesin.B, 'PANELS', []) or []:
        for t, why in ((p['masuk'] + 0.1, f'panel {p["ev"]} masuk'),
                       (p['masuk'] + p['tampil'] - 0.1, f'panel {p["ev"]} keluar')):
            fi = int(round(t * mesin.FPS))
            if f0 <= fi <= f1:
                out.append((fi, why))
    for ev, t in (getattr(mesin.B, 'CARD_IN', {}) or {}).items():
        fi = int(round((t + 0.1) * mesin.FPS))
        if f0 <= fi <= f1:
            out.append((fi, f'kartu {ev} masuk'))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    CL.argumen_umum(ap)
    ap.add_argument('--uji-negatif', action='store_true', help='ganti strip aktif dengan event lain; harus GAGAL')
    args = ap.parse_args()
    mesin, shots = CL.siapkan('CEK_REL', args)
    R = Rel(mesin)
    CL.kop('CEK_REL (S8 + K3(4) + B3-b(5))', mesin, shots,
           ['ambang: 0 frame strip aktif != event tampil; 0 entri prolog sesudah batas bab; 0 node salah simbol; '
            '0 kilas_balik tanpa penanda; 0 pointer topik bertanggal',
            'kontrak penanda kilas balik (bentuk visual TERTUNDA Skipper): elemen baris rel ke-5+ = "kilas_balik"'])
    gagal, diperiksa = [], []
    contoh = None
    for sh in shots:
        sampel = mesin.sampel_shot(sh, CL.frame_tambahan(args) + sampel_tambahan(mesin, sh))
        if not sampel:
            gagal.append(f'{sh["id"]}: shot tanpa sampel')
            continue
        n_sh = 0
        for fi, why in sampel.items():
            _, ctx = mesin.render(fi)
            diperiksa.append(fi)
            rel = [r for r in ctx.rek if r['jenis'] == 'rel']
            tampil = R.tampil(ctx)
            if not rel:
                print(f'== {sh["id"]} f{fi}: rel TIDAK digambar builder — tidak ada keadaan rel untuk diperiksa')
                continue
            rows = rel[-1]['rows']
            v = R.nilai(rows, tampil, sh.get('bab'))
            if contoh is None and tampil[0] is not None:
                contoh = (rows, tampil, sh.get('bab'), fi)
            aktif = rows[-1] if rows else ('', '')
            print(f'== {sh["id"]} f{fi} (t={fi / mesin.FPS:.2f}; {", ".join(why)}) bab {sh.get("bab")}: '
                  f'{len(rows)} baris, aktif "{aktif[0]} · {aktif[1]}", tampil {tampil[0] or "-"} ({tampil[1]}) — '
                  f'{"LOLOS" if not v else str(len(v)) + " pelanggaran"}')
            for x in v:
                print('   GAGAL', x)
                gagal.append(f'{sh["id"]} f{fi}: {x}')
            n_sh += 1
        sys.stdout.flush()
    neg = None
    if args.uji_negatif:
        print()
        print('-- uji negatif --')
        if contoh is None:
            print('  tidak ada frame dengan event tampil')
        else:
            rows, tampil, bab, fi = contoh
            lain = next(((e['rel']['tanggal'], e['rel']['teks'], '-', 'other') for i, e in R.ev.items()
                         if e.get('rel') and i != R.induk(tampil[0])), None)
            palsu = list(rows[:-1]) + [lain]
            v = [x for x in R.nilai(palsu, tampil, bab) if x.startswith('(1)')]
            neg = bool(v)
            print(f'  f{fi}: strip aktif diganti "{lain[0]} · {lain[1]}" -> '
                  f'{"GAGAL (benar): " + v[0] if neg else "LOLOS (SALAH: gerbang tidak menangkap)"}')
            if not neg:
                gagal.append('uji negatif tidak tertangkap — gerbang rusak')
    print()
    print(f'diperiksa: {len(diperiksa)} frame sampel, {len(shots)} shot ({shots[0]["id"]}-{shots[-1]["id"]})')
    print(f'CEK_REL: {"GAGAL" if gagal else "LOLOS"} — {len(gagal)} pelanggaran; berlaku hanya untuk builder '
          f'{mesin.nama_builder} sha256={mesin.sha_builder[:12]}…, plan sha256={mesin.sha_plan[:12]}…, '
          f'rentang {shots[0]["id"]}-{shots[-1]["id"]}')
    CL.tulis_hasil(args.hasil, CL.ringkasan('cek_rel', mesin, shots, gagal, diperiksa, dict(uji_negatif=neg)))
    return 1 if gagal else 0


if __name__ == '__main__':
    sys.exit(main())
