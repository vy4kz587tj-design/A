# -*- coding: utf-8 -*-
# Tüm bölümleri kapak + içindekiler ile tek kitapta birleştirir.
import os, sys, subprocess, importlib
PFX = os.environ.get("PFX", "v2_")
OUTN = os.environ.get("OUTN", "GIS_KURULU_SORU_BANKASI.pdf")
sys.path.insert(0, ".")
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rcanvas
import bookstyle as BS

LB = "/usr/share/fonts/truetype/liberation/"
for n, f in [("DJ","Regular"),("DJB","Bold"),("DJI","Italic"),("DJBI","BoldItalic")]:
    pdfmetrics.registerFont(TTFont(n, LB+"LiberationSans-%s.ttf" % f))
W, H = BS.PAGE
RED = (0.78,0.07,0.09); GRY=(0.42,0.42,0.42); BLK=(0.06,0.06,0.06); NAVY=BS.RED

PARTS = [
 ("BÖLÜM 1 – ANATOMİ", [
   (PFX+"mide.pdf",      "Mide anatomisi",                        "sorular_mide"),
   (PFX+"dil.pdf",       "Dil ve diş anatomisi",                  "sorular_dil"),
   (PFX+"farinks.pdf",   "Farinks ve özefagus anatomisi",         "sorular_farinks"),
   (PFX+"karin.pdf",     "Karın kasları ve inguinal kanal",       "sorular_karin"),
   (PFX+"agiz.pdf",      "Ağız, damak ve tükürük bezleri",        "sorular_agiz"),
   (PFX+"kitap_ana.pdf", "Kitap kaynaklı sorular",                "sorular_kitap_ana"),
 ]),
 ("BÖLÜM 2 – HİSTOLOJİ", [
   (PFX+"ozmh.pdf",      "Özefagus ve mide histolojisi",          "sorular_ozmh"),
   (PFX+"bagirsak.pdf",  "İnce ve kalın bağırsak histolojisi",    "sorular_bagirsak"),
   (PFX+"agizhisto.pdf", "Ağız ve bağlantılı yapılar histolojisi","sorular_agizhisto"),
   (PFX+"tukpank.pdf",   "Tükürük bezleri ve pankreas histolojisi","sorular_tukpank"),
   (PFX+"histoprat.pdf", "Pratik – preparat soruları",            "sorular_histoprat"),
 ]),
 ("BÖLÜM 3 – TIBBİ BİYOKİMYA", [
   (PFX+"karb.pdf",      "Karbonhidrat metabolizması",            "sorular_karb"),
   (PFX+"karb2.pdf",     "Karbonhidrat – ek sorular",             "sorular_karb2"),
 ]),
 ("BÖLÜM 4 – TIBBİ MİKROBİYOLOJİ", [
   (PFX+"enterik.pdf",   "Enterik gram negatif çomaklar",         "sorular_enterik"),
   (PFX+"salmshig.pdf",  "Salmonella ve Shigella",                "sorular_salmshig"),
   (PFX+"neisseria.pdf", "Neisseria ve Moraxella",                "sorular_neisseria"),
   (PFX+"ricnoc.pdf",    "Rickettsia ve Nocardia",                "sorular_ricnoc"),
   (PFX+"chlamyc.pdf",   "Chlamydia ve Mycoplasma",               "sorular_chlamyc"),
   (PFX+"borlep.pdf",    "Borrelia ve Leptospira",                "sorular_borlep"),
   (PFX+"kitap_mik.pdf", "Kitap kaynaklı sorular",                "sorular_kitap_mik"),
 ]),
 ("BÖLÜM 5 – ANATOMİ LABORATUVARI", [
   (PFX+"lab.pdf",       "Atlas (maket) soruları",                "sorular_lab"),
   (PFX+"lab2.pdf",      "Atlas – yapı tanıma soruları",          "sorular_lab2"),
   (PFX+"anoprat.pdf",   "Pratik defteri (maket) soruları",       "sorular_anoprat"),
 ]),
]

HIGH = [
 ("Anatomi", ["İnguinal kanal duvarları ve anulus inguinalis superficialis/profundus",
              "Rektus kılıfı, linea arcuata ve karın kaslarının aponörozları",
              "Truncus coeliacus dalları ve midenin arterleri",
              "Bursa omentalis, foramen epiploicum ve periton bağları",
              "Duodenum parçaları, papilla duodeni major/minor",
              "Dilin kasları ve innervasyonu (n. hypoglossus, n. lingualis, chorda tympani)",
              "Farinks kasları, Killian üçgeni ve özefagusun darlıkları",
              "Tükürük bezleri, kanalları ve otonom innervasyonu"]),
 ("Histoloji", ["Özefagus katmanları ve özefago-kardiyal bezler",
                "Mide bezleri: esas, parietal, mukoz boyun, enteroendokrin hücreler",
                "İnce bağırsak: villus, Lieberkühn kriptleri, Paneth ve M hücreleri",
                "Brunner bezleri ve Peyer plakları",
                "Kalın bağırsak: goblet hücresi yoğunluğu, villus yokluğu",
                "Tükürük bezlerinde seröz/müköz asinus, myoepitel, çizgili kanal",
                "Pankreas: asinus, sentroasiner hücre, Langerhans adacıkları",
                "Diş ve dil papillaları, tat tomurcukları"]),
 ("Biyokimya", ["Glikoliz basamakları, geri dönüşümsüz enzimler ve ATP bilançosu",
                "Glikojen sentezi/yıkımı ve hormonal düzenleme",
                "Glukoneogenez ve glikolizle ortak/ayrı enzimler",
                "Pentoz fosfat yolu: NADPH ve riboz-5-fosfat",
                "Üronik asit yolu, fruktoz ve galaktoz metabolizması",
                "Sitrik asit siklüsü ve düzenleyici enzimler",
                "İnsülin/glukagon etkileri ve GLUT taşıyıcıları",
                "Karbonhidrat sindirimi ve disakkaridazlar"]),
 ("Mikrobiyoloji", ["Enterobacteriaceae ortak özellikleri, laktoz ve H2S ayrımı",
                    "E. coli ishal tipleri (ETEC, EIEC, EPEC, EHEC, EAEC)",
                    "Salmonella antijenleri (O, H, Vi) ve Gruber-Widal testi",
                    "Shigella: hareketsizlik, Shiga toksini, dizanteri",
                    "Besiyerleri: MacConkey, EMB, TSI, XLD, SS agar",
                    "Neisseria: gonokok/meningokok ayrımı, kültür ve virulans",
                    "Riketsiyalar: vektörler, Weil-Felix, doksisiklin",
                    "Lyme hastalığı: eritema migrans, evreler, serolojik tanı"]),
]


def pages(f):
    out = subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout
    for ln in out.splitlines():
        if ln.startswith("Pages:"): return int(ln.split()[1])
    raise RuntimeError(f)


def qcount(mod):
    return len(importlib.import_module(mod).Q)


def front(path, toc, totals, FRONT_PAGES):
    c = rcanvas.Canvas(path, pagesize=BS.PAGE)
    # 1. kapak
    c.setFillColorRGB(*RED); c.rect(0, H-62*mm, W, 62*mm, stroke=0, fill=1)
    c.setFillColorRGB(1,1,1); c.setFont("DJB", 13); c.drawCentredString(W/2, H-20*mm, "DÖNEM II  •  2. KURUL")
    c.setFont("DJB", 31); c.drawCentredString(W/2, H-36*mm, "GASTROİNTESTİNAL SİSTEM")
    c.setFont("DJB", 23); c.drawCentredString(W/2, H-50*mm, "SORU BANKASI")
    c.setFillColorRGB(*BLK); c.setFont("DJ", 13)
    c.drawCentredString(W/2, H-78*mm, "Dönem II  •  Gastrointestinal Sistem ve Metabolizma Ders Kurulu")
    c.setFont("DJB", 15); c.setFillColorRGB(*NAVY)
    c.drawCentredString(W/2, H-96*mm, "%d soru  •  %d sayfa  •  soru + ekran görüntüsü düzeni" % (totals["q"], totals["p"]))
    c.setFillColorRGB(*BLK); c.setFont("DJ", 11); y = H-112*mm
    for ln in ["Slaytlar, lab atlası, pratik defterleri ve konu kitaplarından üretildi",
               "Her soruda: doğru cevap, slayttan birebir gerekçe, çeldirici açıklamaları",
               "Her sorunun altında kaynağın ekran görüntüsü ve kırmızı ok",
               "21/22, 22/23, 23/24 ve 24/25 çıkmış sorularından slaytla örtüşenler işaretli",
               "Bölüm sonlarında cevap anahtarları"]:
        c.drawCentredString(W/2, y, "•  " + ln); y -= 7*mm
    c.setFillColorRGB(*GRY); c.setFont("DJI", 9)
    c.drawCentredString(W/2, 22*mm, "Kişisel çalışma için hazırlanmıştır. Slayt görselleri derslerin kendi materyalidir.")
    c.showPage()
    # 2-3. içindekiler
    def head(t):
        BS.ribbon(c, W, H, [t], y_top=H-14*mm, h=11*mm)
        c.setFillColorRGB(*BLK)
    head("İÇİNDEKİLER"); y = H-42*mm
    for title, rows in toc:
        if y < 30*mm: c.showPage(); head("İÇİNDEKİLER (devam)"); y = H-40*mm
        c.setFont("DJB", 12); c.setFillColorRGB(*NAVY); c.drawString(18*mm, y, title); y -= 8*mm
        c.setFillColorRGB(*BLK)
        for name, nq, pg in rows:
            c.setFont("DJ", 10.5); c.drawString(24*mm, y, name)
            c.setFont("DJ", 9); c.setFillColorRGB(*GRY)
            c.drawRightString(W-38*mm, y, "%d soru" % nq)
            c.setFillColorRGB(*BLK); c.setFont("DJB", 10.5)
            c.drawRightString(W-18*mm, y, "s. %d" % pg)
            c.setStrokeColorRGB(0.8,0.8,0.8); c.setLineWidth(0.4)
            c.line(24*mm+pdfmetrics.stringWidth(name,"DJ",10.5)+3*mm, y+0.8*mm, W-58*mm, y+0.8*mm)
            y -= 6.4*mm
        y -= 3*mm
    c.showPage()
    # 4. nasıl kullanılır
    head("BU KİTAP NASIL KULLANILIR?"); y = H-44*mm
    c.setFont("DJ", 10.5)
    for ln in ["Her bölüm üç parçadan oluşur: (1) fosforlu kalemle işaretlenmiş slaytlar, (2) sorular, (3) cevap anahtarı.",
               "Slayt bölümünde cümleler öğesine göre renkli altı çizgilerle işaretlendi:",
               "    kırmızı = özne / başlık      lacivert = yüklem      yeşil = nesne      siyah = vurgulanan ayrıntı",
               "Soruların altındaki küçük görüntü, cevabın geçtiği slayt parçasıdır; kırmızı ok doğrudan o cümleyi gösterir.",
               "Kırmızı bantta 'Bu PDF'te sayfa N' yazar: o slaydın tam hâline bu numaradan ulaşırsınız.",
               "[Komite] etiketi slayttan üretilmiş soruyu, [Çıkmış soru – yıl, S#] etiketi gerçek sınav sorusunu gösterir.",
               "'Kitapta da soruluyor' satırı, konunun Meditus Anatomi kitabındaki sayfasını verir (kitap metni kopyalanmadı).",
               "Lab bölümünde etiket kırmızı kutuyla kapatılır; yapıyı konumundan tanımanız beklenir.",
               "Her sorunun altında yanlış şıkların neden yanlış olduğu tek tek yazılıdır.",
               "Cevap anahtarında yıldız (*) işareti gerçek çıkmış soruları işaretler."]:
        for seg in [ln[i:i+110] for i in range(0, len(ln), 110)] if len(ln) > 110 else [ln]:
            c.drawString(18*mm, y, seg); y -= 6.4*mm
        y -= 1.2*mm
    y -= 4*mm
    c.setFont("DJB", 12); c.setFillColorRGB(*NAVY); c.drawString(18*mm, y, "Bilmeniz gereken sınırlar"); y -= 8*mm
    c.setFillColorRGB(*BLK); c.setFont("DJ", 10.5)
    for ln in ["Sorular yalnızca slaytlarda/atlasta karşılığı olan bilgilerden üretildi; slayt dışına çıkılmadı.",
               "Çıkmış soruların cevapları slayta göre belirlendi, resmî cevap anahtarı değildir.",
               "Slaytla çelişen ya da slaytta karşılığı olmayan çıkmış sorular kitaba alınmadı.",
               "Telif nedeniyle hiçbir kitabın sorusu ya da sayfası kopyalanmadı; yalnızca konu sayfası referans verildi."]:
        c.drawString(18*mm, y, "•  " + ln); y -= 6.4*mm
    c.showPage()
    # 5-6. yüksek verimli konular
    head("YÜKSEK VERİMLİ KONULAR"); y = H-42*mm
    c.setFont("DJI", 9.5); c.setFillColorRGB(*GRY)
    c.drawString(18*mm, y, "Dört yılın çıkmış sorularında ve slaytlarda en çok tekrar eden başlıklar."); y -= 9*mm
    c.setFillColorRGB(*BLK)
    for ders, konular in HIGH:
        if y < 40*mm: c.showPage(); head("YÜKSEK VERİMLİ KONULAR (devam)"); y = H-40*mm
        c.setFont("DJB", 12); c.setFillColorRGB(*NAVY); c.drawString(18*mm, y, ders); y -= 7.5*mm
        c.setFillColorRGB(*BLK); c.setFont("DJ", 10.3)
        for k in konular:
            c.drawString(22*mm, y, "•  " + k); y -= 6.1*mm
        y -= 3.5*mm
    c.showPage()
    c.save()
    return pages(path)


def layout(FRONT):
    toc = []; order = []; totq = 0
    cur = FRONT + 1
    for title, rows in PARTS:
        trows = []
        for f, name, mod in rows:
            n = pages(f); q = qcount(mod); totq += q
            trows.append((name, q, cur)); order.append(f); cur += n
        toc.append((title, trows))
    return toc, order, totq, cur


def renumber(src, dst, front):
    """Birleştirilmiş kitapta sayfa numaralarını baştan sona sürekli hale getirir."""
    from pypdf import PdfReader, PdfWriter
    import io
    r = PdfReader(src); w = PdfWriter()
    for i, page in enumerate(r.pages):
        if i >= front:
            pw = float(page.mediabox.width); ph = float(page.mediabox.height)
            buf = io.BytesIO()
            oc = rcanvas.Canvas(buf, pagesize=(pw, ph))
            oc.setFillColorRGB(1, 1, 1)
            oc.rect(10*mm, 6*mm, pw-20*mm, 8.5*mm, stroke=0, fill=1)
            BS.page_foot(oc, pw, i+1)
            oc.showPage(); oc.save(); buf.seek(0)
            page.merge_page(PdfReader(buf).pages[0])
        w.add_page(page)
    with open(dst, "wb") as f:
        w.write(f)


def main():
    FRONT = 4
    toc, order, totq, cur = layout(FRONT)
    slides = sum(pages(x) for x in ["mide.pdf","dil.pdf","farinks.pdf","karin.pdf","agiz.pdf","ozmh.pdf",
                                    "bagirsak.pdf","agizhisto.pdf","tukpank.pdf","karb.pdf","enterik.pdf",
                                    "salmshig.pdf","neisseria.pdf","ricnoc.pdf","chlamyc.pdf","borlep.pdf"]) + 35
    totals = {"q": totq, "p": cur-1, "slides": slides}
    for _ in range(6):
        fp = front("front.pdf", toc, totals, FRONT)
        if fp == FRONT: break
        FRONT = fp
        toc, order, totq, cur = layout(FRONT)
        totals = {"q": totq, "p": cur-1, "slides": slides}
    else:
        raise RuntimeError("kapak sayfa sayısı oturmadı")
    out = OUTN
    subprocess.run(["pdfunite"] + ["front.pdf"] + order + ["_merged.pdf"], check=True)
    renumber("_merged.pdf", out, FRONT)
    os.remove("_merged.pdf")
    print("TOPLAM", totq, "soru,", pages(out), "sayfa,", round(os.path.getsize(out)/1e6), "MB")


if __name__ == "__main__":
    main()
