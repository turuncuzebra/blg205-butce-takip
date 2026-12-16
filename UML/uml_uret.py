# -*- coding: utf-8 -*-
"""
UML sinif diyagramini SVG olarak uretir.
Kutulardaki alan ve metotlar final koddaki dosyalarla birebir ayni.
Dort paket var: model, exception, service, app. Toplam 11 dosya, 877 satir.
"""

W = 2100
H = 1340
LH = 14.0
FS = 11.0

parcalar = []


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def kutu(x, y, w, ad, stereo, alanlar, metotlar):
    m_satir = 0
    for m in metotlar:
        m_satir = m_satir + (len(m) if isinstance(m, (list, tuple)) else 1)
    ust = 8 + (13 if stereo else 0) + 21
    h = ust + 7 + len(alanlar) * LH + 7 + m_satir * LH + 10

    parcalar.append('<rect x="%g" y="%g" width="%g" height="%g" fill="#ffffff" '
                    'stroke="#243b2b" stroke-width="1.8"/>' % (x, y, w, h))

    imlec = y + 6
    if stereo:
        imlec += 13
        parcalar.append('<text x="%g" y="%g" font-family="Georgia,serif" font-size="10.5" '
                        'font-style="italic" fill="#4a5a4f" text-anchor="middle">&lt;&lt;%s&gt;&gt;</text>'
                        % (x + w / 2, imlec, esc(stereo)))
    imlec += 16
    stil = 'font-style="italic"' if stereo in ("abstract", "interface") else 'font-weight="bold"'
    parcalar.append('<text x="%g" y="%g" font-family="Georgia,serif" font-size="13.5" %s '
                    'fill="#16261c" text-anchor="middle">%s</text>'
                    % (x + w / 2, imlec, stil, esc(ad)))

    cy = y + ust
    parcalar.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="#243b2b" stroke-width="1.2"/>'
                    % (x, cy, x + w, cy))
    cy += 7 + 11
    for a in alanlar:
        parcalar.append('<text x="%g" y="%g" font-family="Consolas,Menlo,monospace" font-size="%g" '
                        'fill="#243b2b">%s</text>' % (x + 9, cy, FS, esc(a)))
        cy += LH

    cy = y + ust + 7 + len(alanlar) * LH + 7
    parcalar.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="#243b2b" stroke-width="1.2"/>'
                    % (x, cy, x + w, cy))
    cy += 11
    for m in metotlar:
        satirlar = m if isinstance(m, (list, tuple)) else [m]
        for s in satirlar:
            parcalar.append('<text x="%g" y="%g" font-family="Consolas,Menlo,monospace" font-size="%g" '
                            'fill="#243b2b">%s</text>' % (x + 9, cy, FS, esc(s)))
            cy += LH
    return {"x": x, "y": y, "w": w, "h": h}


def baslik(x, y, metin, boyut=13):
    parcalar.append('<text x="%g" y="%g" font-family="Georgia,serif" font-size="%g" '
                    'font-weight="bold" fill="#16261c">%s</text>'
                    % (x, y, boyut, esc(metin)))


def yazi(x, y, metin, boyut=10.5, stil=""):
    parcalar.append('<text x="%g" y="%g" font-family="Georgia,serif" font-size="%g" %s '
                    'fill="#3d4a42">%s</text>' % (x, y, boyut, stil, esc(metin)))


def paket(x, y, w, h, ad):
    parcalar.append('<rect x="%g" y="%g" width="%g" height="%g" fill="#f4f6f3" '
                    'stroke="#7d8d80" stroke-width="1.3" stroke-dasharray="6 4"/>' % (x, y, w, h))
    parcalar.append('<text x="%g" y="%g" font-family="Georgia,serif" font-size="12" '
                    'font-style="italic" fill="#54604f">package %s</text>' % (x + 10, y + 17, esc(ad)))


def _yon(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    uzun = (dx * dx + dy * dy) ** 0.5
    if uzun == 0:
        return 0, -1
    return dx / uzun, dy / uzun


def ok(noktalar, tur="kalinim", kesikli=False):
    d = " ".join("%g,%g" % (p[0], p[1]) for p in noktalar)
    if tur == "uygulama":
        kesikli = True
    dash = ' stroke-dasharray="7 5"' if kesikli else ''
    parcalar.append('<polyline points="%s" fill="none" stroke="#243b2b" stroke-width="1.7"%s/>'
                    % (d, dash))
    son = noktalar[-1]
    dx, dy = _yon(noktalar[-2], son)
    px, py = -dy, dx

    if tur in ("kalinim", "uygulama"):
        b = (son[0] - dx * 13, son[1] - dy * 13)
        a1 = (b[0] + px * 6, b[1] + py * 6)
        a2 = (b[0] - px * 6, b[1] - py * 6)
        parcalar.append('<polygon points="%g,%g %g,%g %g,%g" fill="#ffffff" '
                        'stroke="#243b2b" stroke-width="1.7"/>'
                        % (son[0], son[1], a1[0], a1[1], a2[0], a2[1]))
        parcalar.append('<polygon points="%g,%g %g,%g %g,%g" fill="#ffffff" stroke="none"/>'
                        % (son[0] + dx * 1.5, son[1] + dy * 1.5,
                           b[0] + px * 5.2, b[1] + py * 5.2,
                           b[0] - px * 5.2, b[1] - py * 5.2))
        parcalar.append('<polygon points="%g,%g %g,%g %g,%g" fill="none" '
                        'stroke="#243b2b" stroke-width="1.7"/>'
                        % (son[0], son[1], a1[0], a1[1], a2[0], a2[1]))
    elif tur == "bagimlilik":
        a1 = (son[0] - dx * 11 + px * 5, son[1] - dy * 11 + py * 5)
        a2 = (son[0] - dx * 11 - px * 5, son[1] - dy * 11 - py * 5)
        parcalar.append('<polyline points="%g,%g %g,%g %g,%g" fill="none" '
                        'stroke="#243b2b" stroke-width="1.7"/>'
                        % (a1[0], a1[1], son[0], son[1], a2[0], a2[1]))


# ------------------------------------------------------------------ baslik
baslik(32, 36, "Kişisel Gelir-Gider ve Bütçe Takip Sistemi", 17)
yazi(32, 56, "UML sınıf diyagramı  |  BLG205 Nesne Tabanlı Programlamaya Giriş  |  "
             "Cengiz Kılıç 251205027  |  Final (11 dosya, 4 paket, 877 satır)", 10.5)

# ------------------------------------------------------------------ paketler
paket(20, 70, 1430, 790, "model")
paket(1470, 70, 610, 150, "exception")
paket(1470, 240, 610, 560, "service")
paket(20, 880, 1430, 230, "app")

# ------------------------------------------------------------------ model
rap = kutu(60, 110, 300, "Raporlanabilir", "interface",
           [],
           ["+ raporSatiri() : String"])

cmp = kutu(390, 110, 330, "Comparable<Islem>", "interface",
           [],
           ["+ compareTo(diger : Islem) : int"])

kat = kutu(780, 110, 300, "Kategori", None,
           ["- ad : String",
            "- tip : String"],
           ["+ Kategori(ad, tip)",
            "+ getAd() : String",
            "+ getTip() : String",
            "+ setAd(ad) : void",
            "+ setTip(tip) : void",
            "+ toString() : String"])

hes = kutu(1100, 110, 330, "ButceHesabi", None,
           ["- sahip : String",
            "- ogrenciNo : String",
            "- baslangicBakiye : double",
            "- aylikLimit : double"],
           ["+ ButceHesabi(sahip, ogrenciNo,",
            "              baslangicBakiye, aylikLimit)",
            "+ getBaslangicBakiye() : double",
            "+ getAylikLimit() : double",
            "+ limitAsildiMi(gider) : boolean",
            "+ toString() : String"])

isl = kutu(60, 360, 480, "Islem", "abstract",
           ["- sayac : int   {static}",
            "- id : int",
            "- aciklama : String",
            "- tutar : double",
            "- tarih : LocalDate",
            "- kategori : Kategori"],
           ["+ Islem(aciklama, tutar, tarih, kategori)",
            "        throws GecersizTutarException",
            "# Islem(aciklama, tutar, tarih, kategori, id)",
            "+ getId() : int",
            "+ getAciklama() : String",
            "+ getTutar() : double",
            "+ getTarih() : String",
            "+ getTarihDegeri() : LocalDate",
            "+ getKategori() : Kategori",
            "+ setAciklama(aciklama) : void   {final}",
            "+ setTutar(tutar) : void   {final}",
            "        throws GecersizTutarException",
            "+ setTarih(tarih) : void   {final}",
            "+ butceEtkisi() : double   {abstract}",
            "+ tip() : String   {abstract}",
            "+ compareTo(diger : Islem) : int",
            "+ ayDegeri() : YearMonth",
            "+ raporSatiri() : String",
            "+ dosyaSatiri() : String",
            "+ ekAlan() : String   {protected}",
            "+ toString() : String",
            "+ paraYaz(deger) : String   {static}",
            "# tarihCoz(tarih) : LocalDate   {static}",
            "# temizle(metin) : String   {static}"])

gel = kutu(580, 360, 360, "Gelir", None,
           ["- kaynak : String"],
           ["+ Gelir(aciklama, tutar, tarih, kategori,",
            "        kaynak) throws GecersizTutarException",
            "+ Gelir(..., kaynak, id)",
            "+ getKaynak() : String",
            "+ butceEtkisi() : double",
            "+ tip() : String",
            "+ ekAlan() : String   {protected}",
            "+ toString() : String"])

gid = kutu(580, 560, 360, "Gider", None,
           ["- odeme : String"],
           ["+ Gider(aciklama, tutar, tarih, kategori,",
            "        odeme) throws GecersizTutarException",
            "+ Gider(..., odeme, id)",
            "+ getOdeme() : String",
            "+ butceEtkisi() : double",
            "+ tip() : String",
            "+ ekAlan() : String   {protected}",
            "+ toString() : String"])

sab = kutu(980, 560, 390, "SabitGider", None,
           ["- gun : int"],
           ["+ SabitGider(aciklama, tutar, tarih, kategori,",
            "             odeme) throws GecersizTutarException",
            "+ SabitGider(..., odeme, gun)",
            "+ SabitGider(..., odeme, gun, id)",
            "+ getGun() : int",
            "+ tip() : String",
            "+ ekAlan() : String   {protected}",
            "+ toString() : String"])

# ------------------------------------------------------------------ exception
gt = kutu(1500, 105, 270, "GecersizTutarException", None,
          [],
          [["+ GecersizTutarException(", "        mesaj : String)"]])

kb = kutu(1790, 105, 270, "KayitBulunamadiException", None,
          [],
          [["+ KayitBulunamadiException(", "        mesaj : String)"]])

# ------------------------------------------------------------------ service
serv = kutu(1500, 272, 560, "ButceService", None,
            ["- DOSYA : String   {static}",
             "- AY_BICIM : DateTimeFormatter   {static}",
             "- VARSAYILAN_AY : YearMonth   {static}",
             "- hesap : ButceHesabi",
             "- islemler : ArrayList<Islem>",
             "- kategoriler : HashMap<String, Kategori>",
             "- atlananSatir : int"],
            ["+ ButceService(hesap : ButceHesabi)",
             "+ getIslemler() : ArrayList<Islem>",
             "+ kategoriYokMu() : boolean",
             "+ getAtlananSatir() : int",
             "- anahtar(ad : String) : String",
             "+ kategoriEkle(k : Kategori) : void",
             "+ kategoriBul(ad : String) : Kategori",
             "+ islemEkle(i : Islem) : void",
             "+ islemSil(id : int) : void   {throws KayitBulunamadiException}",
             "+ tumIslemleriListele() : void",
             "+ kategorileriListele() : void",
             "+ toplamGelir() : double",
             "+ toplamGider() : double",
             "+ netBakiye() : double",
             "+ sonAy() : String",
             "- ayCoz(ay : String) : YearMonth",
             "+ aylikGider(ay : String) : double",
             "+ butceOzeti() : void",
             "+ tipAnalizi() : void",
             "+ sirala(tutaraGore : boolean) : ArrayList<Islem>",
             "+ kategoriOzeti() : HashMap<String, Double>",
             "+ aylikRapor(ay : String) : ArrayList<String>",
             "+ yukle() : boolean",
             "- islemSatiriOlustur(parca : String[]) : void",
             "+ kaydet() : boolean"])

# ------------------------------------------------------------------ app
mai = kutu(60, 920, 820, "Main", None,
           [],
           ["+ main(args : String[]) : void   {static}",
            "- satir(g : Scanner) : String   {static}",
            "- sil(servis : ButceService, g : Scanner) : void   {static}",
            "- rapor(servis : ButceService, g : Scanner) : void   {static}",
            "- tutarCoz(metin : String) : double   {static}",
            "- ekle(servis : ButceService, g : Scanner, gelirMi : boolean) : void   {static}",
            "- ornekVerileriYukle(servis : ButceService) : void   {static}"])

# ------------------------------------------------------------------ oklar
# kalitim: bos ucgen ok
ok([(580, 430), (540, 430)], "kalinim")
ok([(580, 640), (540, 640)], "kalinim")
ok([(980, 646), (940, 646)], "kalinim")

# arayuz uygulama: kesikli cizgi, bos ucgen ok
ok([(150, 360), (150, 191)], "uygulama")
ok([(405, 360), (405, 191)], "uygulama")

# iliskilendirme: duz cizgi, uclarda cokluk
ok([(930, 283), (930, 340), (470, 340), (470, 360)], "iliski")
yazi(938, 300, "1")
yazi(478, 352, "*")

ok([(1430, 300), (1460, 300), (1460, 500), (1500, 500)], "iliski")
yazi(1436, 293, "1")
yazi(1468, 492, "1")

ok([(540, 820), (1460, 820), (1460, 540), (1500, 540)], "iliski")
yazi(548, 812, "*")
yazi(1482, 532, "1")

# bagimlilik: kesikli cizgi, acik ok
ok([(1775, 272), (1775, 201)], "bagimlilik", kesikli=True)
ok([(880, 990), (1440, 990), (1440, 640), (1500, 640)], "bagimlilik", kesikli=True)

# ------------------------------------------------------------------ aciklama
parcalar.append('<rect x="20" y="1130" width="2060" height="190" fill="#fdfbf3" '
                'stroke="#8a6d3b" stroke-width="1.2" stroke-dasharray="5 4"/>')
baslik(40, 1158, "Okuma anahtarı", 12)
yazi(40, 1182, "- private      + public      # protected      {static} sınıfa ait      {abstract} gövdesi alt sınıfta")
yazi(40, 1204, "italik ad ve <<abstract>> / <<interface>> : soyut sınıf ve arayüz")
yazi(40, 1226, "kesikli çizgi + içi boş üçgen : arayüz uygulama (implements)")
yazi(40, 1248, "düz çizgi + içi boş üçgen : kalıtım (extends)")
yazi(40, 1270, "kesikli çizgi + açık ok : bağımlılık, bir sınıf diğerini kullanıyor")
yazi(40, 1292, "düz çizgi : ilişkilendirme, uçlardaki sayılar çokluk (1 - 1, 1 - *)")
yazi(1140, 1158, "Islem soyut olduğu için doğrudan nesnesi üretilemez.", 10, 'font-style="italic"')
yazi(1140, 1180, "ArrayList<Islem> içinde Gelir, Gider ve SabitGider birlikte tutulur.", 10, 'font-style="italic"')
yazi(1140, 1202, "GecersizTutarException: Islem.setTutar fırlatır.", 10, 'font-style="italic"')
yazi(1140, 1224, "KayitBulunamadiException: ButceService.islemSil fırlatır.", 10, 'font-style="italic"')
yazi(1140, 1246, "ButceService, data/islemler.txt dosyasını yukle ve kaydet metotlarıyla okur ve yazar; id alanı dosyada saklanır.", 10, 'font-style="italic"')
yazi(1140, 1268, "Kategori ve ButceHesabi, Islem ve ButceService ile ilişkilidir.", 10, 'font-style="italic"')
yazi(1140, 1290, "Dosya işlemleri ayrı sınıf değildir, ButceService içindedir.", 10, 'font-style="italic"')

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">\n'
       '<rect width="%d" height="%d" fill="#ffffff"/>\n%s\n</svg>'
       % (W, H, W, H, W, H, "\n".join(parcalar)))

import os
KLASOR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(KLASOR, "uml.svg"), "w", encoding="utf-8") as f:
    f.write(svg)

html = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>'
        '@page{size:A3 landscape;margin:0}html,body{margin:0;padding:0}'
        'svg{display:block;width:420mm;height:297mm}</style></head><body>%s</body></html>' % svg)
with open(os.path.join(KLASOR, "uml_baski.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("uml.svg ve uml_baski.html yazildi")
