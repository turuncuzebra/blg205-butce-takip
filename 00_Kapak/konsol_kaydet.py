"""Konsol kayitlarini yeniden uretir.

Programi boru hattiyla calistirir, kullanicinin yazdigi degerleri istemlerin
yanina yerlestirir. Boylece rapora giren ekran goruntuleri gercek oturumdur.
Her oturumdan once veri dosyasi baslangic haline getirilir, oturum sonunda
da baslangic haline doner. Kullanim: python 00_Kapak/konsol_kaydet.py
"""
import subprocess
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
KAYIT = KOK / "Kod" / "konsol-kayitlari"
VERI = KOK / "Kod" / "data" / "islemler.txt"
JAVA = r"C:/Program Files/Java/jdk-25/bin/java.exe"
SINIF = KOK / "Kod" / "build"

BASLANGIC = """K|Maas|GELIR
K|Burs|GELIR
K|Kira|GIDER
K|Fatura|GIDER
K|Market|GIDER
I|1|Gelir|Proje geliri|32000.0|01.11.2026|Maas|Serbest
I|2|Gelir|Burs|6000.0|05.11.2026|Burs|Burs
I|3|Sabit Gider|Ev kirasi|12500.0|05.11.2026|Kira|Havale|5
I|4|Sabit Gider|Internet faturasi|650.0|10.11.2026|Fatura|Otomatik odeme|10
I|5|Gider|Market alisverisi|2450.0|12.11.2026|Market|Kredi karti
I|6|Gider|Java kitabi|580.0|14.11.2026|Market|Nakit
"""


def baslangic_yaz():
    """Veri dosyasini ornek verilerle sifirlar."""
    VERI.parent.mkdir(parents=True, exist_ok=True)
    VERI.write_text(BASLANGIC, encoding="utf-8", newline="\n")


def oturum(ad, komutlar, dosya_yok=False):
    """Tek bir oturumu calistirip istem ve cevaplarla birlikte kaydeder."""
    if dosya_yok:
        VERI.unlink(missing_ok=True)
    else:
        baslangic_yaz()
    surec = subprocess.run(
        [JAVA, "-Dfile.encoding=UTF-8", "-cp", str(SINIF), "app.Main"],
        cwd=str(KOK / "Kod"),
        input="\n".join(deger for _, deger in komutlar) + "\n",
        capture_output=True, text=True, encoding="utf-8",
    )
    metin = surec.stdout.replace("\r\n", "\n")
    konum = 0
    parcalar = []
    for istem, deger in komutlar:
        bulundu = metin.find(istem, konum)
        if bulundu < 0:
            raise SystemExit("%s: istem bulunamadi %r" % (ad, istem))
        bulundu += len(istem)
        parcalar.append(metin[konum:bulundu])
        parcalar.append(deger + "\n")
        konum = bulundu
    parcalar.append(metin[konum:])
    sonuc = "".join(parcalar)
    (KAYIT / ad).write_text(sonuc, encoding="utf-8", newline="\r\n")
    baslangic_yaz()
    print(ad, "->", len(sonuc.splitlines()), "satir")


KAYIT.mkdir(parents=True, exist_ok=True)
for eski in KAYIT.glob("*.txt"):
    eski.unlink()

SEC = "Seciminiz: "
ACIK = "Aciklama: "
TUTAR = "Tutar: "
TARIH = "Tarih (gg.aa.yyyy): "
KATEGORI = "Kategori adi: "
KAYNAK = "Kaynak: "
ODEME = "Odeme yontemi: "
SABIT = "Sabit gider mi? (e/h): "
SIL = "Silinecek numara: "
SIRA = "1) Tarih 2) Tutar: "
RAPOR = "1) Kategori ozeti 2) Aylik rapor: "
AY = "Ay (MM.yyyy): "

# e: acilis, listele, ozet, tur analizi
oturum("e.txt", [(SEC, "1"), (SEC, "2"), (SEC, "3"), (SEC, "0")])

# a: dogru gelir ekleme
oturum("a.txt", [
    (SEC, "4"),
    (ACIK, "Kitap telifi"), (TUTAR, "1500,50"), (TARIH, "15.11.2026"),
    (KATEGORI, "Maas"), (KAYNAK, "Telif"),
    (SEC, "0"),
])

# b: dogru gider ekleme
oturum("b.txt", [
    (SEC, "5"),
    (ACIK, "Kirtasiye"), (TUTAR, "350"), (TARIH, "13.11.2026"),
    (KATEGORI, "Market"), (ODEME, "Nakit"), (SABIT, "h"),
    (SEC, "0"),
])

# c: tutar sayi degil
oturum("c.txt", [
    (SEC, "4"),
    (ACIK, "Deneme kaydi"), (TUTAR, "abc"), (TARIH, "13.11.2026"),
    (KATEGORI, "Maas"), (KAYNAK, "Serbest"),
    (SEC, "0"),
])

# d: tutar sifir, ozel istisna
oturum("d.txt", [
    (SEC, "4"),
    (ACIK, "Deneme kaydi"), (TUTAR, "0"), (TARIH, "13.11.2026"),
    (KATEGORI, "Maas"), (KAYNAK, "Serbest"),
    (SEC, "0"),
])

# f: gelire gider kategorisi
oturum("f.txt", [
    (SEC, "4"),
    (ACIK, "Deneme kaydi"), (TUTAR, "100"), (TARIH, "13.11.2026"),
    (KATEGORI, "Kira"), (KAYNAK, "Serbest"),
    (SEC, "0"),
])

# g: gidere gelir kategorisi
oturum("g.txt", [
    (SEC, "5"),
    (ACIK, "Deneme kaydi"), (TUTAR, "100"), (TARIH, "13.11.2026"),
    (KATEGORI, "Maas"), (ODEME, "Nakit"), (SABIT, "h"),
    (SEC, "0"),
])

# h: takvimde olmayan tarih
oturum("h.txt", [
    (SEC, "4"),
    (ACIK, "Deneme kaydi"), (TUTAR, "100"), (TARIH, "31.02.2026"),
    (KATEGORI, "Maas"), (KAYNAK, "Serbest"),
    (SEC, "0"),
])

# i: tutara gore ve tarihe gore siralama
oturum("i.txt", [(SEC, "7"), (SIRA, "2"), (SEC, "7"), (SIRA, "1"), (SEC, "0")])

# j: kategori ozeti ve aylik rapor
oturum("j.txt", [
    (SEC, "8"), (RAPOR, "1"),
    (SEC, "8"), (RAPOR, "2"), (AY, "11.2026"),
    (SEC, "0"),
])

# k: kayit silme, olmayan kayit, sayi olmayan numara
oturum("k.txt", [
    (SEC, "6"), (SIL, "6"),
    (SEC, "6"), (SIL, "99"),
    (SEC, "6"), (SIL, "abc"),
    (SEC, "0"),
])

# m: veri dosyasi yokken acilis
oturum("m.txt", [(SEC, "1"), (SEC, "0")], dosya_yok=True)

# n: gecersiz menu secimi
oturum("n.txt", [(SEC, "9"), (SEC, "0")])

# s: sabit gider ekleme ve binlik ayiricili tutar
oturum("s.txt", [
    (SEC, "5"),
    (ACIK, "Su faturasi"), (TUTAR, "1.500"), (TARIH, "20.11.2026"),
    (KATEGORI, "Fatura"), (ODEME, "Havale"), (SABIT, "e"),
    (SEC, "0"),
])
