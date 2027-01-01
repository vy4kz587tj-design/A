"""Uygulamadaki kurul, ders ve konu sırası. Spotu olmayan konu uygulamada görünmez."""
ANATOMI, FHE, BIYOKIMYA, MIKRO, PANEL = "#7744ec", "#009f1f", "#ff5b00", "#c311b6", "#00829b"

KURULLAR = [
    {"id": "k1", "ad": "1. Kurul", "alt": "Dolaşım sistemi ve mikrobiyoloji", "renk": "#7700c6", "dersler": [
        {"id": "k1-an", "ad": "Anatomi", "renk": ANATOMI, "konular": [
            ("k1_an_thorax", "Thorax Duvarı ve Anatomisi"),
            ("k1_an_kalp", "Kalbin Dış Yüzü, Boşlukları ve Kapakları"),
            ("k1_an_kalp2", "Kalbin İzdüşümü, Duvarı ve İletim Sistemi"),
            ("k1_an_kalp3", "Koroner Dolaşım ve Büyük Damarlar"),
            ("k1_an_fetal", "Fetal Dolaşım ve Kalp Anomalileri"),
            ("k1_an_arter1", "Arterler 1: Aorta, Baş ve Boyun"),
            ("k1_an_arter2", "Arterler 2: Üst Ekstremite, Göğüs, Karın"),
            ("k1_an_arter3", "Arterler 3: Pelvis ve Alt Ekstremite"),
            ("k1_an_ven", "Venler"),
            ("k1_an_lenf", "Lenfatik Dolaşım")]},
        {"id": "k1-hi", "ad": "Histoloji Embriyoloji", "renk": FHE, "konular": []},
        {"id": "k1-mb", "ad": "Mikrobiyoloji", "renk": MIKRO, "konular": [
            ("k1_mb_konak1", "Konak-Parazit İlişkileri I"),
            ("k1_mb_konak2", "Konak-Parazit İlişkileri II"),
            ("k1_mb_mikrobiyota1", "Mikrobiyota I"),
            ("k1_mb_mikrobiyota2", "Mikrobiyota II"),
            ("k1_mb_staf", "Stafilokoklar"),
            ("k1_mb_strep", "Streptokoklar"),
            ("k1_mb_coryne", "Aerop Sporsuz Gram Pozitif Çomaklar"),
            ("k1_mb_bacillus", "Aerop Sporlu Gram Pozitif Çomak"),
            ("k1_mb_lab", "Laboratuvar Araç ve Gereçleri")]}]},
    {"id": "k3", "ad": "3. Kurul", "alt": "Sindirim sistemi ve metabolizma", "renk": "#00b98b", "dersler": [
        {"id": "k3-an", "ad": "Anatomi", "renk": ANATOMI, "konular": [
            ("an_agiz", "Ağız Boşluğu ve Tükürük Bezleri"),
            ("an_dil", "Dil ve Diş"),
            ("an_pharynx", "Pharynx ve Oesophagus"),
            ("an_karin", "Karın Kasları ve İnguinal Kanal"),
            ("an_mide", "Mide"),
            ("an_bagirsak", "Bağırsaklar"),
            ("an_karaciger", "Karaciğer ve Safra Yolları"),
            ("an_pankreas", "Pankreas ve Dalak"),
            ("an_periton", "Periton"),
            ("an_arter", "Karın Arterleri ve Portal Dolaşım")]},
        {"id": "k3-fz", "ad": "Fizyoloji", "renk": "#2e4ee7", "konular": [
            ("fz_yapi", "Sindirim Sisteminin Yapısı ve Organizasyonu"),
            ("fz_motilite", "Gastrointestinal Motilite"),
            ("fz_salgi", "Sindirim Kanalının Salgıları"),
            ("fz_sindirim", "Sindirim"),
            ("fz_emilim", "Emilim"),
            ("fz_beslenme", "Beslenmenin Düzenlenmesi")]},
        {"id": "k3-hi", "ad": "Histoloji Embriyoloji", "renk": FHE, "konular": [
            ("hi_sindirim", "Sindirim Sistemi ve Ağız Boşluğu"),
            ("hi_ozmide", "Özefagus ve Mide"),
            ("hi_bagirsak", "İnce ve Kalın Bağırsak"),
            ("hi_tukpank", "Tükürük Bezleri ve Pankreas"),
            ("hi_kcsafra", "Karaciğer ve Safra Kesesi"),
            ("hi_gelisim", "Sindirim Sisteminin Gelişimi")]},
        {"id": "k3-bk", "ad": "Biyokimya", "renk": BIYOKIMYA, "konular": [
            ("bk_karb", "Karbonhidrat Metabolizması"),
            ("bk_lipit", "Lipit Metabolizması ve Obezite"),
            ("bk_protein", "Protein Metabolizması"),
            ("bk_hemostaz", "Hemostaz")]},
        {"id": "k3-mb", "ad": "Mikrobiyoloji", "renk": MIKRO, "konular": [
            ("mb_enterik", "Enterik Gram Negatif Bakteriler"),
            ("mb_salmonella", "Salmonella ve Shigella"),
            ("mb_kivrik", "Kıvrık Gram Negatif Çomaklar"),
            ("mb_nonferm", "Nonfermentatif Gram Negatifler"),
            ("mb_kucuk", "Aerop Gram Negatif Küçük Basiller"),
            ("mb_neisseria", "Neisseria ve Moraxella"),
            ("mb_anaerob_gn", "Fakültatif Anaerop Gram Negatif Basiller"),
            ("mb_anaerop", "Anaerop Bakteriler"),
            ("mb_sporlu", "Anaerop Sporlu Basiller"),
            ("mb_chlamydia", "Chlamydia ve Mycoplasma"),
            ("mb_rickettsia", "Rickettsia ve Nocardia"),
            ("mb_borrelia", "Borrelia ve Leptospira"),
            ("mb_lab", "Gram Negatif Bakterilerde Laboratuvar Tanısı")]},
        {"id": "k3-pn", "ad": "Panel", "renk": PANEL, "konular": [
            ("pn_obezite", "Erişkin Obezitesi")]}]},
]

# Slayt metni farklı adlı dosyada duran konular (denetim için)
METIN = {"k1_an_kalp2": "k1_an_kalp", "k1_an_kalp3": "k1_an_kalp"}
