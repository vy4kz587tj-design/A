# -*- coding: utf-8 -*-
"""Küçük PDF parçalarında gömülü TrueType fontlardan yalnız kullanılan harfleri bırakır (boyut için). Harf sırası, genişlikler ve kod tabloları
aynen kalır; kullanılmayan harflerin çizimi boşaltılır, o yüzden görünüm değişmez. Kullanım: kirp(pikepdf.Pdf)"""
import hashlib, io
import pikepdf
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph
from fontTools import agl

_akis, _tt, _hazir = {}, {}, {}


def _coz(ham, st):
    """içerik akışı -> (yazılar [(font adı, metin baytları)], kullanılan nesne adları)"""
    if ham in _akis: return _akis[ham]
    yazi, xo, f, yig = [], set(), None, []
    for op in pikepdf.parse_content_stream(st):
        o = str(op.operator)
        if o == "Tf": f = str(op.operands[0])
        elif o == "q": yig.append(f)
        elif o == "Q" and yig: f = yig.pop()
        elif o in ("Tj", "'", '"'): yazi.append((f, bytes(op.operands[-1])))
        elif o == "TJ": yazi.append((f, b"\x00" * 0 + b"".join(bytes(x) for x in op.operands[0] if isinstance(x, pikepdf.String))))
        elif o == "Do": xo.add(str(op.operands[0]))
        elif o == "gs": xo.add("gs" + str(op.operands[0]))
    _akis[ham] = yazi, xo; return _akis[ham]


def _gez(st, res, kul, gor, ham=None):
    ham = ham or hashlib.md5(st.read_bytes() if isinstance(st, pikepdf.Stream) else st.obj["/Contents"].read_bytes()).digest()
    yazi, xo = _coz(ham, st)
    for ad, b in yazi:
        fo = res.get("/Font", {}).get(ad) if ad else None
        if fo is not None: kul.setdefault(fo.objgen if fo.is_indirect else id(fo), [fo, set()])[1].add(b)
    for ad in xo:
        if ad.startswith("gs"):
            e = res.get("/ExtGState", {}).get(ad[2:]); sm = e.get("/SMask") if e is not None else None; ob = sm.get("/G") if isinstance(sm, pikepdf.Dictionary) else None
        else: ob = res.get("/XObject", {}).get(ad)
        if ob is None or ob.get("/Subtype") != "/Form" or ob.objgen in gor: continue
        gor.add(ob.objgen); _gez(ob, ob.get("/Resources", res), kul, gor)


def _gid(tt, kod, fo):
    """tek baytlı font: kodların gidebileceği bütün harfler (okuyucular farklı tabloya bakabilir)"""
    enc = fo.get("/Encoding"); fark = {}
    if isinstance(enc, pikepdf.Dictionary) and "/Differences" in enc:
        i = 0
        for v in enc["/Differences"]:
            if isinstance(v, pikepdf.Name): fark[i] = str(v)[1:]; i += 1
            else: i = int(v)
    out = set(); ters = tt.getReverseGlyphMap()
    for c in kod:
        u = {c, 0xF000 + c, 0xF100 + c, 0xF200 + c} | {ord(ch) for e in ("cp1252", "mac_roman", "cp1254") for ch in bytes([c]).decode(e, "ignore")}
        if c in fark:
            u |= {ord(ch) for ch in agl.toUnicode(fark[c])}
            if fark[c] in ters: out.add(ters[fark[c]])
        for t in tt["cmap"].tables if "cmap" in tt else []:
            for x in u:
                if x in t.cmap: out.add(ters[t.cmap[x]])
        if not ("cmap" in tt and tt["cmap"].tables): out.add(c)
    return out


def kirp(d):
    kul, gor = {}, set()
    for pg in d.pages:
        pg.contents_coalesce(); _gez(pg, pg.obj.get("/Resources", {}), kul, gor)
    dosya = {}                                                       # font dosyası -> kullanılan harfler (iki font nesnesi aynı dosyayı paylaşabilir)
    for fo, by in kul.values():
        t0 = fo.get("/Subtype") == "/Type0"; k = fo["/DescendantFonts"][0] if t0 else fo; fd = k.get("/FontDescriptor")
        if fd is None or "/FontFile2" not in fd: continue
        ff = fd["/FontFile2"]; h, kay = dosya.setdefault(ff.objgen, [ff, set()]); ham = hashlib.md5(ff.read_raw_bytes()).digest()
        if ham not in _tt:
            try: _tt[ham] = (ff.read_bytes(), TTFont(io.BytesIO(ff.read_bytes()), recalcBBoxes=False, recalcTimestamp=False, lazy=True))
            except Exception: _tt[ham] = None
        if not _tt[ham] or kay is None: dosya[ff.objgen][1] = None; continue
        if t0:
            m = k.get("/CIDToGIDMap", "/Identity")
            if str(fo.get("/Encoding")) not in ("/Identity-H", "/Identity-V") or not (isinstance(m, pikepdf.Stream) or str(m) == "/Identity"): dosya[ff.objgen][1] = None; continue
            m = m.read_bytes() if isinstance(m, pikepdf.Stream) else None
            for b in by:
                for i in range(0, len(b) - 1, 2):
                    c = b[i] << 8 | b[i + 1]; kay.add(c if m is None else (m[2 * c] << 8 | m[2 * c + 1] if 2 * c + 1 < len(m) else 0))
        else: kay |= _gid(_tt[ham][1], {c for b in by for c in b}, fo)
    for ff, kay in dosya.values():
        if kay is None: continue
        ham = hashlib.md5(ff.read_raw_bytes()).digest(); key = (ham, frozenset(kay))
        if key not in _hazir:
            veri, _ = _tt[ham]; tt = TTFont(io.BytesIO(veri), recalcBBoxes=False, recalcTimestamp=False)
            try:
                g = tt["glyf"]; sira = tt.getGlyphOrder(); al, bak = set(), [sira[i] for i in kay | {0} if i < len(sira)]
                while bak:
                    a = bak.pop()
                    if a in al: continue
                    al.add(a); gl = g[a]
                    if gl.isComposite(): bak += [c.glyphName for c in gl.components]
                for a in sira:
                    if a not in al: g.glyphs[a] = Glyph()
                for t in ("DSIG", "GPOS", "GSUB", "GDEF", "kern", "LTSH", "hdmx", "VDMX", "gasp", "name", "meta"):
                    if t in tt: del tt[t]
                b = io.BytesIO(); tt.save(b); _hazir[key] = b.getvalue()
            except Exception: _hazir[key] = None
        v = _hazir[key]
        if v: ff.write(v); ff["/Length1"] = len(v)
    return d
