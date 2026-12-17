# -*- coding: utf-8 -*-
"""On slaytlik sunumu (Sunum.pptx) uretir."""
import sys
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

KOK = Path(__file__).resolve().parent.parent
EKRAN = KOK / "00_Kapak" / "ekran"
CIKTI = KOK / ("Sunum/Sunum_Calisma.pptx" if "--calisma" in sys.argv else "Sunum.pptx")
CALISMA = "--calisma" in sys.argv

KREM = RGBColor(0xFB, 0xF9, 0xF5)
BORDO = RGBColor(0x8B, 0x1A, 0x1A)
KOYU = RGBColor(0x16, 0x26, 0x1C)
YESIL = RGBColor(0x24, 0x3B, 0x2B)
GRI = RGBColor(0x5A, 0x62, 0x5C)
KUTU = RGBColor(0xF1, 0xEC, 0xE4)
KODBG = RGBColor(0x1E, 0x1E, 0x1E)
KODFG = RGBColor(0xE8, 0xE8, 0xE8)
BEYAZ = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


def yeni():
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = KREM
    return s


def metin(slide, x, y, w, h, satirlar, boyut=16, renk=KOYU, kalin=False,
          font="Calibri", hiza=PP_ALIGN.LEFT, aralik=4, dikey=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = dikey
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    if isinstance(satirlar, str):
        satirlar = [satirlar]
    for i, s in enumerate(satirlar):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = hiza
        p.space_after = Pt(aralik)
        r = p.add_run()
        r.text = s
        r.font.size = Pt(boyut)
        r.font.bold = kalin
        r.font.name = font
        r.font.color.rgb = renk
    return tb


def kutu(slide, x, y, w, h, dolgu=KUTU, cizgi=BORDO, kalin=1.25,
         sekil=MSO_SHAPE.ROUNDED_RECTANGLE):
    s = slide.shapes.add_shape(sekil, Inches(x), Inches(y), Inches(w), Inches(h))
    if dolgu is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = dolgu
    if cizgi is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = cizgi
        s.line.width = Pt(kalin)
    s.shadow.inherit = False
    if sekil == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.10
    return s


def kutu_metin(slide, x, y, w, h, baslik, altlar=(), boyut=15, alt_boyut=11.5,
               dolgu=KUTU, cizgi=BORDO, renk=KOYU):
    s = kutu(slide, x, y, w, h, dolgu=dolgu, cizgi=cizgi)
    tf = s.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = baslik
    r.font.size = Pt(boyut)
    r.font.bold = True
    r.font.name = "Calibri"
    r.font.color.rgb = renk
    for a in altlar:
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        r2 = p2.add_run()
        r2.text = a
        r2.font.size = Pt(alt_boyut)
        r2.font.name = "Calibri"
        r2.font.color.rgb = YESIL
    return s


def kod(slide, x, y, w, h, metin_kod, boyut=11):
    s = kutu(slide, x, y, w, h, dolgu=KODBG, cizgi=None, sekil=MSO_SHAPE.RECTANGLE)
    tf = s.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.14)
    tf.margin_right = Inches(0.10)
    tf.margin_top = Inches(0.10)
    tf.margin_bottom = Inches(0.08)
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for i, satir in enumerate(metin_kod.strip("\n").split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(0)
        r = p.add_run()
        r.text = satir if satir else " "
        r.font.size = Pt(boyut)
        r.font.name = "Consolas"
        r.font.color.rgb = KODFG
    return s


def ok(slide, x1, y1, x2, y2, renk=BORDO, kalin=1.75, kesikli=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                   Inches(x2), Inches(y2))
    c.line.color.rgb = renk
    c.line.width = Pt(kalin)
    ln = c.line._get_or_add_ln()
    if kesikli:
        dash = etree.SubElement(ln, qn("a:prstDash"))
        dash.set("val", "dash")
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle")
    return c


def cerceve(slide, no, baslik):
    metin(slide, 0.55, 0.22, 6.0, 0.3, "BLG205 · Dönem Projesi", 10.5, BORDO, True)
    metin(slide, 10.9, 0.22, 1.85, 0.3, "%d / 10" % no, 10.5, GRI, hiza=PP_ALIGN.RIGHT)
    metin(slide, 0.55, 0.52, 12.2, 0.7, baslik, 27, KOYU, True)
    kutu(slide, 0.55, 1.22, 12.23, 0.025, dolgu=BORDO, cizgi=None, sekil=MSO_SHAPE.RECTANGLE)


def alt_not(slide, metn, kod=""):
    if CALISMA and kod:
        metin(slide, 0.55, 6.68, 12.2, 0.35, metn, 11, GRI)
        metin(slide, 0.55, 6.95, 12.2, 0.35, "Kod: " + kod, 10.5, BORDO, True)
    else:
        metin(slide, 0.55, 6.95, 12.2, 0.35, metn, 11, GRI)


# ---------------------------------------------------------------- 1 kapak
s = yeni()
kutu(s, 0.0, 0.0, 0.22, 7.5, dolgu=BORDO, cizgi=None, sekil=MSO_SHAPE.RECTANGLE)
metin(s, 0.75, 1.05, 6.8, 0.4, "BLG205 · DÖNEM PROJESİ", 14, BORDO, True)
metin(s, 0.75, 1.55, 6.9, 1.9, ["Kişisel Gelir Gider ve", "Bütçe Takip Sistemi"], 40, KOYU, True, aralik=2)
kutu(s, 0.75, 3.62, 2.2, 0.035, dolgu=BORDO, cizgi=None, sekil=MSO_SHAPE.RECTANGLE)
metin(s, 0.75, 3.85, 6.55, 0.9,
      "Menü tabanlı, verisini metin dosyasında saklayan, saf Java ile yazılmış bütçe takip uygulaması.",
      15.5, YESIL, aralik=0)
metin(s, 0.75, 5.15, 6.8, 0.4, "Cengiz Kılıç · 251205027", 20, KOYU, True)
metin(s, 0.75, 5.6, 6.8, 0.4, "Yapay Zekâ ve Makine Öğrenmesi", 14, GRI)
metin(s, 0.75, 6.05, 6.8, 0.4, "18 Aralık 2026", 14, GRI)
res = s.shapes.add_picture(str(EKRAN / "ekran1.png"), Inches(7.55), Inches(1.7), width=Inches(5.25))
kutu(s, 7.47, 1.62, 5.41, 0.03 + res.height / 914400, dolgu=None, cizgi=BORDO, kalin=1.0,
     sekil=MSO_SHAPE.RECTANGLE)
metin(s, 7.55, 1.7 + res.height / 914400 + 0.12, 5.25, 0.3,
      "Gerçek çalışma çıktısı: menü ve altı örnek kayıt", 10.5, GRI, hiza=PP_ALIGN.CENTER)
if CALISMA:
    metin(s, 0.75, 6.45, 6.6, 0.35,
          "Kod: Kod/src/ → 11 dosya · data/islemler.txt → 6 örnek kayıt", 10.5, BORDO, True)

# ---------------------------------------------------------------- 2 problem
s = yeni()
cerceve(s, 2, "Problem ve kapsam")
kutu_metin(s, 0.55, 1.45, 5.95, 0.55, "Problem", (), 16, dolgu=BORDO, cizgi=None, renk=BEYAZ)
metin(s, 0.72, 2.12, 5.65, 2.3, [
    "Gelir ve gider notları defter, mesaj ve banka uygulaması arasında dağınık.",
    "Ay sonunda net durum ve hangi kategoride ne kadar harcandığı belirsiz.",
    "Aylık limit aşıldığında bunu zamanında gösteren bir araç yok.",
], 15, KOYU, aralik=10)
kutu_metin(s, 6.83, 1.45, 5.95, 0.55, "Çözüm", (), 16, dolgu=BORDO, cizgi=None, renk=BEYAZ)
metin(s, 7.0, 2.12, 5.65, 2.3, [
    "Tek menüden gelir ve gider kaydı, anlık liste ve özet.",
    "Kayıtlar data/islemler.txt dosyasında kalıcı, açılışta geri yüklenir.",
    "Kategori özeti, aylık rapor ve limit uyarısı.",
], 15, KOYU, aralik=10)
kutu(s, 0.55, 4.55, 12.23, 0.02, dolgu=BORDO, cizgi=None, sekil=MSO_SHAPE.RECTANGLE)
metin(s, 0.55, 4.78, 6.0, 0.35, "Kimler kullanır", 15, BORDO, True)
metin(s, 0.55, 5.18, 6.0, 1.2, [
    "Burs ve aile desteğiyle geçinen öğrenci",
    "Maaş ve ek gelirle geçinen çalışan",
    "Kira, fatura gibi sabit giderleri takip eden kişi",
], 13.5, KOYU, aralik=3)
metin(s, 6.83, 4.78, 6.0, 0.35, "Kapsam", 15, BORDO, True)
metin(s, 6.83, 5.18, 6.0, 1.2, [
    "10 işlev: ekle, listele, sil, sırala, özet, analiz, 2 rapor, dosya",
    "11 dosya (10 sınıf, 1 arayüz), 4 paket, 881 satır",
    "Harici kütüphane yok, veritabanı yok",
    "Tek kullanıcı, konsol arayüz, Türk lirası",
], 13.5, KOYU, aralik=3)
alt_not(s, "Veri tek dosyada: data/islemler.txt · derleme ve çalıştırma README.txt içinde",
        "app/Main.java → ornekVerileriYukle, ekle, rapor · service/ButceService.java → butceOzeti, yukle, kaydet · model/ButceHesabi.java → limitAsildiMi")

# ---------------------------------------------------------------- 3 mimari
s = yeni()
cerceve(s, 3, "Sınıf tasarımı: 11 dosya, 4 paket")
kutu_metin(s, 0.55, 1.65, 2.45, 1.1, "app · Main", ["menü, okuma, try-catch"], 14, 11, dolgu=KUTU)
kutu_metin(s, 3.55, 1.65, 3.1, 1.1, "service · ButceService", ["hesaplama, listeler, raporlar"], 14, 11, dolgu=KUTU)
kutu_metin(s, 7.15, 1.65, 2.85, 1.1, "data/islemler.txt", ["ButceService içinde", "yukle / kaydet"], 14, 11, dolgu=KUTU)
kutu_metin(s, 3.55, 4.2, 5.6, 1.35, "model (7 dosya)",
           ["Islem (soyut) · Gelir · Gider · SabitGider",
            "Kategori · ButceHesabi · Raporlanabilir"], 14.5, 11.5, dolgu=KUTU)
kutu_metin(s, 9.55, 4.2, 3.25, 1.35, "exception (2 dosya)",
           ["GecersizTutarException", "KayitBulunamadiException"], 14, 10.5, dolgu=KUTU)
ok(s, 3.0, 2.2, 3.55, 2.2)
metin(s, 3.05, 1.88, 0.5, 0.25, "kullanır", 8.5, GRI, hiza=PP_ALIGN.CENTER)
ok(s, 6.65, 2.2, 7.15, 2.2)
ok(s, 5.1, 2.75, 5.1, 4.2)
metin(s, 5.18, 3.35, 0.7, 0.25, "kullanır", 8.5, GRI)
ok(s, 9.15, 4.87, 9.55, 4.87)
metin(s, 0.55, 4.45, 2.75, 1.0, [
    "Katmanlar:",
    "app → service → model",
    "service → data (yukle, kaydet)",
    "model → exception",
], 13, YESIL, aralik=3)
metin(s, 0.55, 5.95, 12.2, 0.5,
      "Hesaplama, listeleme ve raporlar ButceService içinde. Doğrulama model sınıflarında, Main yalnızca menü ve girdide.",
      14, KOYU, True)
metin(s, 0.55, 6.42, 12.2, 0.5,
      "UML diyagramı: UML.pdf (A3 yatay) · sınıflar, alanlar, erişim belirleyicileri, kalıtım, arayüz uygulama, ilişkilendirme",
      11.5, GRI)
alt_not(s, "Yönerge kuralı: iş mantığını main metodunda toplayan projeler tasarım puanı alamaz.",
        "src/ → app/Main.java, service/ButceService.java, model/ (7 dosya), exception/ (2 dosya)")

# ---------------------------------------------------------------- 4 kalitim
s = yeni()
cerceve(s, 4, "Kapsülleme, kalıtım ve soyut sınıf")
kutu_metin(s, 0.55, 1.6, 3.75, 1.0, "Islem (soyut)", ["butceEtkisi() · tip() soyut"], 14.5, 10.5)
kutu_metin(s, 0.55, 3.25, 1.65, 0.8, "Gelir", ["+ tutar"], 14, 10)
kutu_metin(s, 2.65, 3.25, 1.65, 0.8, "Gider", ["- tutar"], 14, 10)
kutu_metin(s, 2.65, 4.85, 1.85, 0.8, "SabitGider", ["gun"], 14, 10)
ok(s, 1.37, 3.25, 1.37, 2.6)
ok(s, 3.47, 3.25, 3.47, 2.6)
ok(s, 3.57, 4.85, 3.57, 4.05)
metin(s, 0.55, 5.85, 4.0, 0.9, [
    "Tüm alanlar private, erişim getter ve setter ile.",
    "Setter doğrular, geçersiz tutarda istisna fırlatır.",
    "static sayaç her yeni kayda otomatik #id verir, numara yalnızca başarılı eklemede verilir ve dosyada saklanır.",
], 12, KOYU, aralik=4)
kod(s, 4.95, 1.45, 7.83, 5.0, """
public abstract class Islem implements Comparable<Islem>, Raporlanabilir {
    private double tutar;                   // private alan
    public abstract double butceEtkisi();   // govdesi yok
    public abstract String tip();
}
public class Gelir extends Islem {          // model/Gelir.java
    @Override public double butceEtkisi() { return getTutar(); }
}
public class Gider extends Islem {          // model/Gider.java
    @Override public double butceEtkisi() { return -getTutar(); }
}
public class SabitGider extends Gider {     // uc seviye kalitim
    @Override public String tip() { return "Sabit Gider"; }
}
""", 11)
alt_not(s, "super(...) ortak alanları üst sınıftan doldurur · toString ve tip alt sınıflarda ezilir · geçersiz tutarda sayaç artmaz · SabitGider otomatik aylık kayıt üretmez",
        "model/Islem.java → alanlar, setTutar, sayac, butceEtkisi, tip · model/Gelir.java, Gider.java, SabitGider.java → super, @Override, toString")

# ---------------------------------------------------------------- 5 arayuz
s = yeni()
cerceve(s, 5, "Çok biçimlilik, arayüz ve sıralama")
kutu_metin(s, 0.4, 1.45, 2.3, 1.1, "Raporlanabilir", ["«interface»", "raporSatiri() : String"], 14, 10.5)
kutu_metin(s, 2.85, 1.45, 2.2, 1.1, "Comparable<Islem>", ["«interface»", "compareTo(diger) : int"], 13.5, 10.5)
kutu_metin(s, 1.35, 3.25, 4.15, 0.95, "Islem (soyut)", ["iki arayüzü de uygular"], 14.5, 10.5)
ok(s, 1.55, 3.25, 1.55, 2.55, kesikli=True)
ok(s, 3.95, 3.25, 3.95, 2.55, kesikli=True)
metin(s, 0.55, 4.65, 5.2, 1.6, [
    "Aynı çağrı, farklı davranış:",
    "Gelir +32000,00 TL · Gider -2450,00 TL",
    "Sabit Gider -12500,00 TL",
    "Çağrılan metot nesnenin gerçek türünde çalışır.",
], 13.5, KOYU, aralik=5)
kod(s, 6.1, 1.45, 6.68, 5.0, """
// liste ust tipten: ArrayList<Islem>
private ArrayList<Islem> islemler = new ArrayList<>();

// cok bicimlilik: ayni cagri, farkli sonuc
islem.butceEtkisi();   // Gelir +, Gider -

// Comparable: tarih, sonra id
islemler.stream().sorted()

// Comparator: tutar, buyukten kucuge
islemler.stream().sorted(
    Comparator.comparingDouble(
        Islem::getTutar).reversed())

// Raporlanabilir: satiri nesne uretir
.map(Raporlanabilir::raporSatiri)
""", 10.5)
alt_not(s, "compareTo sözleşmesi: küçükse negatif, eşitse sıfır, büyükse pozitif döner.",
        "model/Islem.java → implements, compareTo, raporSatiri · service/ButceService.java → sirala, aylikRapor")

# ---------------------------------------------------------------- 6 istisna
s = yeni()
cerceve(s, 6, "İstisna yönetimi: iki özel istisna")
kutu_metin(s, 0.55, 1.45, 3.45, 0.62, "Kullanıcı girişi", [], 12.5, dolgu=KUTU)
kutu_metin(s, 0.55, 2.35, 3.45, 0.72, "Main.ekle: try { new Gelir(...) }", [], 12.5, dolgu=KUTU)
kutu_metin(s, 0.55, 3.3, 3.45, 0.72, "Islem.setTutar → throw", [], 12.5, dolgu=KUTU)
kutu_metin(s, 0.55, 4.25, 3.45, 0.72, "Main: catch → mesaj", [], 12.5, dolgu=KUTU)
ok(s, 2.27, 2.07, 2.27, 2.35)
ok(s, 2.27, 3.07, 2.27, 3.3)
ok(s, 2.27, 4.02, 2.27, 4.25)
kutu_metin(s, 0.55, 5.35, 3.45, 0.95, "islemSil(id)",
           ["throw → catch → kayit bulunamadi"], 12.5, 10.5)
kutu_metin(s, 4.55, 1.45, 4.0, 0.85, "GecersizTutarException", ["tutar sifir veya eksi olamaz."], 13, 10)
kutu_metin(s, 8.75, 1.45, 4.03, 0.85, "KayitBulunamadiException", ["kayit bulunamadi: #99"], 13, 10)
kod(s, 4.55, 2.55, 8.23, 4.0, """
try {
    double tutar = tutarCoz(tutarMetni);
    if (kategori == null) {
        System.out.println("Hata: kategori bulunamadi. Kayit eklenmedi.");
        return;
    }
    Islem islem;
    if (gelirMi) {
        islem = new Gelir(aciklama, tutar, tarih, kategori, ekBilgi);
    } else if (sabitMi) {
        islem = new SabitGider(aciklama, tutar, tarih, kategori, ekBilgi);
    } else {
        islem = new Gider(aciklama, tutar, tarih, kategori, ekBilgi);
    }
    servis.islemEkle(islem);
    System.out.println("Kayit eklendi. Numara: #" + islem.getId());
} catch (NumberFormatException e) {
    System.out.println("Hata: tutar sayi olmali. Kayit eklenmedi.");
} catch (GecersizTutarException | IllegalArgumentException e) {
    System.out.println("Hata: " + e.getMessage() + " Kayit eklenmedi.");
}
""", 10)
alt_not(s, "Checked exception: yakalamayı derleyici zorunlu tutar. Program çökmez, kayıt eklenmez, menüye dönülür.",
        "exception/ → GecersizTutarException, KayitBulunamadiException · model/Islem.java → setTutar, setTarih · app/Main.java → ekle, sil · service/ButceService.java → islemSil")

# ---------------------------------------------------------------- 7 koleksiyon
s = yeni()
cerceve(s, 7, "Koleksiyonlar: ArrayList ve HashMap")
kutu_metin(s, 0.55, 1.45, 5.95, 0.55, "ArrayList", (), 16, dolgu=BORDO, cizgi=None, renk=BEYAZ)
metin(s, 0.72, 2.15, 5.65, 1.9, [
    "ArrayList<Islem> islemler: bütün kayıtlar",
    "islemEkle: add, islemSil: Iterator ile remove",
    "Kapasite alanı yok, liste kendini büyütür",
], 14, KOYU, aralik=6)
kutu_metin(s, 6.83, 1.45, 5.95, 0.55, "HashMap", (), 16, dolgu=BORDO, cizgi=None, renk=BEYAZ)
metin(s, 7.0, 2.15, 5.65, 1.9, [
    "HashMap<String, Kategori> kategoriler",
    "kategoriBul(\"maas\") tek adımda kategoriyi bulur",
    "Anahtar küçük harf: Maas, MAAS, KİRA aynı kapıya çıkar",
    "kategoriOzeti() HashMap<String, Double> döndürür",
], 14, KOYU, aralik=6)
kod(s, 0.55, 4.05, 12.23, 2.45, """
private ArrayList<Islem> islemler = new ArrayList<>();
private HashMap<String, Kategori> kategoriler = new HashMap<>();

private String anahtar(String ad) {
    return ad.trim().replace('\\u0130', 'i').replace('\\u0131', 'i').toLowerCase(Locale.ROOT);
}

public Kategori kategoriBul(String ad) {
    if (ad == null) return null;
    return kategoriler.get(anahtar(ad));
}
""", 10.5)
alt_not(s, "Kategori araması HashMap.get ile tek adımda, kayıtlar ArrayList.add ile eklenir",
        "service/ButceService.java → islemler, kategoriler, kategoriEkle, kategoriBul, islemSil, kategoriOzeti")

# ---------------------------------------------------------------- 8 dosya
s = yeni()
cerceve(s, 8, "Dosya işlemleri: data/islemler.txt")
kod(s, 0.55, 1.5, 6.6, 3.45, """
K|Maas|GELIR
K|Kira|GIDER
I|1|Gelir|Proje geliri|32000.0|01.11.2026|Maas|Serbest
I|3|Sabit Gider|Ev kirasi|12500.0|05.11.2026|Kira|Havale|5
I|5|Gider|Market alisverisi|2450.0|12.11.2026|Market|Kredi karti
""", 10)
metin(s, 0.55, 5.05, 6.6, 0.5,
      "Satır türü: K kategori, I işlem · id dosyada · alanlar | ile ayrılır · UTF-8", 12, GRI)
kutu_metin(s, 7.45, 1.5, 5.33, 0.85, "Açılış → yukle()", [], 13.5, dolgu=KUTU)
kutu_metin(s, 7.45, 2.55, 5.33, 0.85, "Dosya var → satırları oku", ["K: Kategori · I: Gelir, Gider, SabitGider"], 13.5, 10.5, dolgu=KUTU)
kutu_metin(s, 7.45, 3.6, 5.33, 0.85, "Dosya yok → mesaj + örnek veri", [], 13.5, dolgu=KUTU)
kutu_metin(s, 7.45, 4.95, 5.33, 0.85, "Çıkış → kaydet()", [], 13.5, dolgu=KUTU)
ok(s, 10.1, 2.35, 10.1, 2.55)
ok(s, 10.1, 3.4, 10.1, 3.6)
alt_not(s, "Bozuk satır atlanır, sayısı uyarıyla yazılır · | boşluğa çevrilir · BOM atılır · id korunur · dosya yoksa program çökmez",
        "service/ButceService.java → DOSYA, yukle, kaydet · app/Main.java → ornekVerileriYukle")

# ---------------------------------------------------------------- 9 stream
s = yeni()
cerceve(s, 9, "Lambda ve Stream")
kod(s, 0.55, 1.45, 7.5, 5.05, """
public double toplamGelir() {
    return islemler.stream().filter(i -> i.butceEtkisi() > 0)
            .mapToDouble(Islem::butceEtkisi).sum();
}

public ArrayList<String> aylikRapor(String ay) {
    YearMonth ayDegeri = ayCoz(ay);
    return islemler.stream().filter(i -> i.ayDegeri().equals(ayDegeri)).sorted()
            .map(Raporlanabilir::raporSatiri)
            .collect(Collectors.toCollection(ArrayList::new));
}
""", 10.5)
metin(s, 8.35, 1.45, 4.45, 0.35, "Metot → Stream işlemleri", 14, BORDO, True)
metin(s, 8.35, 1.95, 4.45, 4.2, [
    "toplamGelir / toplamGider → filter, mapToDouble, sum",
    "sonAy → map, max, orElse",
    "aylikGider → filter, mapToDouble, sum",
    "tipAnalizi → filter, count",
    "sirala → sorted, Comparator, collect",
    "kategoriOzeti → collect, groupingBy, summingDouble",
    "aylikRapor → filter, sorted, map, collect",
], 12.5, KOYU, aralik=10)
alt_not(s, "Lambda: i -> i.butceEtkisi() > 0 · metot referansı: Islem::butceEtkisi · en az 2 Stream işlemi şartı fazlasıyla karşılandı",
        "service/ButceService.java → toplamGelir, toplamGider, sonAy, aylikGider, tipAnalizi, sirala, kategoriOzeti, aylikRapor · model/Islem.java → butceEtkisi · model/Raporlanabilir.java → raporSatiri")

# ---------------------------------------------------------------- 10 ozet
s = yeni()
cerceve(s, 10, "Demo ve özet")
metin(s, 0.55, 1.45, 4.3, 0.35, "Menü (app/Main.java)" if CALISMA else "Menü", 14, BORDO, True)
metin(s, 0.55, 1.9, 4.3, 3.6, [
    "1) Listele",
    "2) Özet",
    "3) Tür analizi",
    "4) Gelir ekle",
    "5) Gider ekle",
    "6) Sil",
    "7) Sırala (1 tarih, 2 tutar)",
    "8) Raporlar (1 kategori, 2 aylık)",
    "0) Çıkış (kaydeder)",
], 13, KOYU, aralik=3)
metin(s, 0.55, 5.6, 4.3, 0.9,
      "Canlı demo: altı kayıt yüklü açılır, özet gösterilir, hatalı tutar ve sabit gider denenir, aylık rapor alınır.",
      11.5, GRI, aralik=2)
konumlar = [(5.05, 1.45, "ekran1.png"), (8.85, 1.45, "ekran2.png"),
            (5.05, 3.95, "ekran3.png"), (8.85, 3.95, "ekran4.png")]
for x, y, ad in konumlar:
    r = s.shapes.add_picture(str(EKRAN / ad), Inches(x), Inches(y), width=Inches(3.6))
    kutu(s, x - 0.03, y - 0.03, 3.66, r.height / 914400 + 0.06, dolgu=None, cizgi=BORDO, kalin=0.75,
         sekil=MSO_SHAPE.RECTANGLE)
metin(s, 0.55, 6.55, 12.2, 0.45,
      "Özet: 8 zorunlu gereksinim tamam · 11 dosya, 4 paket, 881 satır · Git + JUnit (19 test) + Javadoc · Teşekkürler",
      14, KOYU, True, hiza=PP_ALIGN.CENTER)

prs.save(str(CIKTI))
print("yazildi:", CIKTI, len(prs.slides._sldIdLst), "slayt")
