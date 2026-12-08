# -*- coding: utf-8 -*-
# Biyokimya – TÜMTUS GİS: Sindirim biyokimyası (pankreas enzimleri, safra asitleri)
def S(exp, oe, f=None, kod=None, d=None, **kw):
    return dict(exp=exp, oe=oe, f=f, kod=kod, d=d, **kw)
LJ = 'k_bk_lipojenez'; LI = 'k_bk_lipit'

SOL = {
'2006_sonbahar#23': S("Duodenumda **enteropeptidaz (enterokinaz)** tripsinojeni **tripsin**e çevirir. Tripsin hem diğer tripsinojenleri (otokatalitik) hem kimotripsinojen, proelastaz, prokarboksipeptidaz ve profosfolipaz A₂'yi aktive eder.",
  ["Elastaz diğerlerini aktive etmez.", "Karboksipeptidaz aktive etmez.", "Kimotripsin aktive etmez.", "Doğru. **Tripsin** ortak aktivatördür.", "Lipaz zimojen olarak salınmaz (kolipaz prokolipaz olarak salınır)."],
  f="Tripsin", d=None, kod="Enterokinaz → TRİPSİN → hepsi."),
'2006_sonbahar#30': S("Fırçamsı kenar enzimleri: **maltaz, sükraz-izomaltaz, laktaz, trehalaz**, aminopeptidaz, **dipeptidaz**, enteropeptidaz. **Ribonükleaz** (ve deoksiribonükleaz) **pankreas** enzimidir.",
  ["Fırçamsı kenar.", "Fırçamsı kenar.", "Fırçamsı kenar.", "Fırçamsı kenar.", "Doğru. **Ribonükleaz** pankreastan."],
  f="ribonükleaz", d=None, kod="Nükleaz = pankreas · disakkaridaz/dipeptidaz = fırçamsı kenar."),
'2007_ilkbahar#24': S("**Safra**: safra tuzları, fosfolipid (lesitin) ve kolesterolden oluşan **karışık miseller** içerir. Miseller kolesterolün çözünürlüğünü sağlar ve yağ sindiriminde lipid emilimini kolaylaştırır.",
  ["Doğru. **Safra**.", "Mide salgısında misel yoktur.", "Tükürükte misel yoktur.", "Pankreas salgısı enzim ve HCO₃⁻ içerir.", "İnce bağırsak salgısı misel içermez (miseller lümende safra ile oluşur)."],
  f="misel", d=None, kod="Misel = safra tuzu + lesitin + kolesterol."),
'2007_ilkbahar#34': S("Sekonder safra asitleri bağırsak bakterileri ile 7α-dehidroksilasyonla oluşur: kolik → deoksikolik, kenodeoksikolik → **litokolik asit**. Litokolik asit **çözünürlüğü düşük**tür, büyük kısmı geri emilmeyip **dışkıyla atılır** ve **hepatotoksik**tir.",
  ["Kolik asit primerdir ve geri emilir.", "Doğru. **Litokolik asit**.", "Glikokolik asit konjuge, geri emilir.", "Taurokolik asit konjuge, geri emilir.", "Kenodeoksikolik asit primerdir ve geri emilir."],
  f="litokolik", d=LJ, kod="LİTOkolik = taş gibi, emilmez, toksik."),
'2007_sonbahar#38': S("Safra asitleri karaciğerde **glisin** veya **taurin** ile konjuge edilir (pKa düşer, iyonize olur, deterjan özelliği artar): **glikokolik**, taurokolik, glikokenodeoksikolik asit vb.",
  ["Kolik asit serbest (konjuge olmayan) primer asittir.", "Deoksikolik asit serbest sekonder asittir.", "Kenodeoksikolik asit serbest primerdir.", "Doğru. **Glikokolik asit** (kolik + glisin).", "Litokolik asit serbest sekonderdir."],
  f="glisin", d=LJ, kod="Konjuge = GLİSİN veya TAURİN eki."),
'2012_sonbahar#35': S("Pankreas proteazları **proenzim** olarak salgılanır: tripsinojen, kimotripsinojen, **proelastaz**, prokarboksipeptidaz (ve profosfolipaz A₂). **Lipaz** ve **amilaz** aktif formda salgılanır.",
  ["Lipaz aktif salgılanır.", "Doğru. **I, II ve V**.", "Amilaz aktif salgılanır.", "Lipaz ve amilaz aktif salgılanır.", "Lipaz ve amilaz aktif salgılanır."],
  f="Tripsin", d=None, kod="Proteazlar = ZİMOJEN · lipaz/amilaz = aktif."),
'2014_ilkbahar#52': S("Safra asitleri karaciğerde (BAAT enzimi) **glisin** (insanda baskın, ≈3:1) veya **taurin** ile amid bağı yaparak konjuge olur.",
  ["Lösin kullanılmaz.", "Tirozin kullanılmaz.", "Alanin kullanılmaz.", "Valin kullanılmaz.", "Doğru. **Glisin**."],
  f="glisin", d=LJ, kod="Safra asidi + GLİSİN / TAURİN."),
'2020_sonbahar#45': S("Primer safra asitleri: **kolik asit** (3α, 7α, **12α** – üç OH) ve **kenodeoksikolik asit** (**3α, 7α** – iki OH). Deoksikolik asit (3α, 12α) sekonderdir. Yalnız **kenodeoksikolik asit** 3 ve 7. pozisyonlarda iki OH taşıyan primer asittir.",
  ["Deoksikolik asit sekonderdir (3, 12).", "Doğru. **Yalnız III**.", "Kolik asidin üç OH'u vardır.", "Kolik asidin üç OH'u vardır.", "I sekonderdir."],
  f="kenodeoksikolik", d=LJ, kod="Kolik = 3,7,12 · Keno = 3,7 · Deoksi = 3,12 · Lito = 3."),
'2021_ilkbahar#50': S("**Fosfolipaz A₂**, pankreastan **profosfolipaz A₂** olarak salgılanır. Duodenumda **tripsin** ile aktive olur; aktivitesi için **safra tuzları** ve Ca²⁺ gerekir. Fosfolipidin 2. pozisyonundaki yağ asidini ayırır → lizofosfolipid.",
  ["Fosfolipaz A₁ pankreastan proenzim olarak salınmaz.", "Doğru. **Fosfolipaz A₂**.", "Fosfolipaz B (lizofosfolipaz) bu şekilde aktive olmaz.", "Fosfolipaz C hücre içi sinyal enzimidir.", "Fosfolipaz D hücre içi enzimdir."],
  f="Fosfolipaz", d=None, kod="Profosfolipaz A₂ + tripsin + safra tuzu + Ca²⁺.",
  o=["Fosfolipaz A₁", "Fosfolipaz A₂", "Fosfolipaz B", "Fosfolipaz C", "Fosfolipaz D"]),
}
