# -*- coding: utf-8 -*-
# Kitabı, yükleme sınırına sığan ciltler hâlinde üretir. Her cilt kendi kapağı,
# içindekileri, kullanım sayfası ve yüksek verimli konular sayfasıyla gelir.
import os, sys, subprocess, importlib
sys.path.insert(0, ".")
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rcanvas
from make_book import PARTS, HIGH, pages, qcount

LB = "/usr/share/fonts/truetype/liberation/"
for n, f in [("DJ","Regular"),("DJB","Bold"),("DJI","Italic"),("DJBI","BoldItalic")]:
    pdfmetrics.registerFont(TTFont(n, LB+"LiberationSans-%s.ttf" % f))
W, H = A4
RED=(0.78,0.07,0.09); GRY=(0.42,0.42,0.42); BLK=(0.06,0.06,0.06); NAVY=(0.08,0.25,0.62)

P = {t: rows for t, rows in PARTS}
VOLS = [
 ("CİLT 1", "ANATOMİ", ["BÖLÜM 1 – ANATOMİ", "BÖLÜM 5 – ANATOMİ LABORATUVARI"], ["Anatomi"]),
 ("CİLT 2", "HİSTOLOJİ", ["BÖLÜM 2 – HİSTOLOJİ"], ["Histoloji"]),
 ("CİLT 3", "TIBBİ BİYOKİMYA", ["BÖLÜM 3 – TIBBİ BİYOKİMYA"], ["Biyokimya"]),
 ("CİLT 4", "TIBBİ MİKROBİYOLOJİ", ["BÖLÜM 4 – TIBBİ MİKROBİYOLOJİ"], ["Mikrobiyoloji"]),
]
HOWTO = [
 "Her bölüm üç parçadan oluşur: (1) fosforlu kalemle işaretlenmiş slaytlar, (2) sorular, (3) cevap anahtarı.",
 "Slaytlarda cümleler öğesine göre renkli altı çizgilerle işaretlendi:",
 "     kırmızı = özne / başlık       lacivert = yüklem       yeşil = nesne       siyah = vurgulanan ayrıntı",
 "Sorunun altındaki görüntü, cevabın geçtiği slayt parçasıdır; kırmızı ok doğrudan o cümleyi gösterir.",
 "Kırmızı bantta 'Bu PDF'te sayfa N' yazar: slaydın tam hâline o sayfadan ulaşırsınız.",
 "[Komite] slayttan üretilmiş soruyu, [Çıkmış soru – yıl, S#] gerçek sınav sorusunu gösterir.",
 "'Kitapta da soruluyor' satırı konunun Meditus Anatomi kitabındaki sayfasını verir.",
 "Lab bölümünde etiket kırmızı kutuyla kapatılır; yapıyı konumundan tanımanız beklenir.",
 "Her sorunun altında yanlış şıkların neden yanlış olduğu tek tek yazılıdır.",
 "Cevap anahtarında yıldız (*) gerçek çıkmış soruları işaretler.",
]
LIMITS = [
 "Sorular yalnızca slaytlarda/atlasta karşılığı olan bilgilerden üretildi; slayt dışına çıkılmadı.",
 "Çıkmış soruların cevapları slayta göre belirlendi, resmî cevap anahtarı değildir.",
 "Slaytla çelişen ya da slaytta karşılığı olmayan çıkmış sorular kitaba alınmadı.",
 "Telif nedeniyle hiçbir kitabın sorusu ya da sayfası kopyalanmadı; yalnızca konu sayfası referans verildi.",
]


def front(path, vol, konu, toc, totq, totp, nvol, idx, highkeys):
    c = rcanvas.Canvas(path, pagesize=A4)
    c.setFillColorRGB(*RED); c.rect(0, H-58*mm, W, 58*mm, stroke=0, fill=1)
    c.setFillColorRGB(1,1,1); c.setFont("DJB", 28); c.drawCentredString(W/2, H-30*mm, "GİS KURULU SORU BANKASI")
    c.setFont("DJB", 20); c.drawCentredString(W/2, H-46*mm, "%s  –  %s" % (vol, konu))
    c.setFillColorRGB(*BLK); c.setFont("DJ", 13)
    c.drawCentredString(W/2, H-78*mm, "Dönem II  •  Gastrointestinal Sistem ve Metabolizma Ders Kurulu")
    c.setFont("DJB", 15); c.setFillColorRGB(*NAVY)
    c.drawCentredString(W/2, H-95*mm, "Bu cilt: %d soru, %d sayfa   (toplam %d ciltten %d.)" % (totq, totp, nvol, idx))
    c.setFillColorRGB(*BLK); c.setFont("DJ", 11); y = H-112*mm
    for ln in ["Tamamı ders slaytlarından ve lab atlasından üretildi",
               "Her soruda: doğru cevap, slayttan birebir gerekçe, çeldirici açıklamaları",
               "Her soruda kaynağın ekran görüntüsü ve kırmızı ok",
               "21/22, 22/23, 23/24 ve 24/25 çıkmış sorularından slaytla örtüşenler işaretli",
               "Bölüm sonlarında cevap anahtarları"]:
        c.drawCentredString(W/2, y, "•  " + ln); y -= 7*mm
    c.setFillColorRGB(*GRY); c.setFont("DJI", 9)
    c.drawCentredString(W/2, 22*mm, "Kişisel çalışma için hazırlanmıştır. Slayt görselleri derslerin kendi materyalidir.")
    c.showPage()

    def head(t):
        c.setFillColorRGB(*RED); c.setFont("DJB", 16); c.drawString(18*mm, H-24*mm, t)
        c.setStrokeColorRGB(*RED); c.setLineWidth(1.2); c.line(18*mm, H-27*mm, W-18*mm, H-27*mm)
        c.setFillColorRGB(*BLK)

    head("İÇİNDEKİLER"); y = H-40*mm
    for title, rows in toc:
        if y < 30*mm: c.showPage(); head("İÇİNDEKİLER (devam)"); y = H-40*mm
        c.setFont("DJB", 12); c.setFillColorRGB(*NAVY); c.drawString(18*mm, y, title); y -= 8*mm
        c.setFillColorRGB(*BLK)
        for name, nq, pg in rows:
            c.setFont("DJ", 10.5); c.drawString(24*mm, y, name)
            c.setFont("DJ", 9); c.setFillColorRGB(*GRY); c.drawRightString(W-38*mm, y, "%d soru" % nq)
            c.setFillColorRGB(*BLK); c.setFont("DJB", 10.5); c.drawRightString(W-18*mm, y, "s. %d" % pg)
            c.setStrokeColorRGB(0.8,0.8,0.8); c.setLineWidth(0.4)
            c.line(24*mm+pdfmetrics.stringWidth(name,"DJ",10.5)+3*mm, y+0.8*mm, W-58*mm, y+0.8*mm)
            y -= 6.4*mm
        y -= 3*mm
    y -= 2*mm
    c.setFont("DJI", 9.5); c.setFillColorRGB(*GRY)
    c.drawString(18*mm, y, "Diğer ciltler: " + "  •  ".join("%s %s" % (v, k) for v, k, _, _ in VOLS if v != vol))
    c.showPage()

    head("BU KİTAP NASIL KULLANILIR?"); y = H-42*mm
    c.setFont("DJ", 10.5)
    for ln in HOWTO:
        c.drawString(18*mm, y, ln); y -= 6.6*mm
    y -= 6*mm
    c.setFont("DJB", 12); c.setFillColorRGB(*NAVY); c.drawString(18*mm, y, "Bilmeniz gereken sınırlar"); y -= 8*mm
    c.setFillColorRGB(*BLK); c.setFont("DJ", 10.5)
    for ln in LIMITS:
        c.drawString(18*mm, y, "•  " + ln); y -= 6.6*mm
    y -= 8*mm
    c.setFont("DJB", 12); c.setFillColorRGB(*NAVY); c.drawString(18*mm, y, "Bu cildin yüksek verimli konuları"); y -= 8*mm
    c.setFillColorRGB(*BLK)
    for ders, konular in HIGH:
        if ders not in highkeys: continue
        c.setFont("DJ", 10.3)
        for k in konular:
            if y < 22*mm: c.showPage(); head("YÜKSEK VERİMLİ KONULAR (devam)"); y = H-40*mm; c.setFont("DJ", 10.3)
            c.drawString(22*mm, y, "•  " + k); y -= 6.2*mm
    c.showPage(); c.save()
    return pages(path)


def main():
    outs = []
    for i, (vol, konu, keys, highkeys) in enumerate(VOLS, start=1):
        FRONT = 3
        for _ in range(6):
            toc = []; order = []; totq = 0; cur = FRONT + 1
            for k in keys:
                trows = []
                for f, name, mod in P[k]:
                    n = pages(f); q = qcount(mod); totq += q
                    trows.append((name, q, cur)); order.append(f); cur += n
                toc.append((k, trows))
            fp = front("fv%d.pdf" % i, vol, konu, toc, totq, cur-1, len(VOLS), i, highkeys)
            if fp == FRONT: break
            FRONT = fp
        else:
            raise RuntimeError("kapak oturmadı")
        out = "GIS_SORU_BANKASI_C%d_%s.pdf" % (i, konu.split()[-1].replace("İ","I"))
        subprocess.run(["pdfunite", "fv%d.pdf" % i] + order + [out], check=True)
        mb = os.path.getsize(out) / 1048576
        print("%-42s %4d soru  %4d sayfa  %6.1f MiB" % (out, totq, pages(out), mb), flush=True)
        outs.append(out)
    print(" ".join(outs))


if __name__ == "__main__":
    main()
