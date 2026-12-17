"""Final rapor PDF ureteci.

Kapak + govde HTML uretir, Chrome ile A4 PDF basar, sonra reportlab ile
her sayfaya altbilgi (ders adi, proje adi, sayfa numarasi) ekler.
Govde metni, tablolar, kod ve konsol bloklari 11-12 punto, satir araligi 1,15.
"""
import os, re, subprocess, sys, html, unicodedata

import pypdf
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
CHROME = r"C:/Program Files/Google/Chrome/Application/chrome.exe"
LOGO = KOK / "00_Kapak/assets/image1.png"
KAYIT = KOK / "Kod/konsol-kayitlari"
CIKTI = KOK / "Rapor.pdf"


CSS = """
@page { size: A4; margin: 20mm 18mm 24mm 18mm; }
* { box-sizing: border-box; }
body { font-family: 'Calibri', 'Segoe UI', Arial, sans-serif; font-size: 11pt;
       line-height: 1.15; color: #111; margin: 0; }
h1 { font-size: 12pt; margin: 4pt 0 3pt 0; padding-bottom: 3pt; border-bottom: 1.5pt solid #8b1a1a;
     page-break-after: avoid; break-after: avoid; }
h2 { font-size: 11.5pt; margin: 3pt 0 1pt 0; color: #8b1a1a; page-break-after: avoid;
     break-after: avoid; }
h3 { font-size: 11pt; margin: 3pt 0 1pt 0; page-break-after: avoid; break-after: avoid; }
p { margin: 0 0 2pt 0; text-align: justify; orphans: 2; widows: 2; }
ul, ol { margin: 0 0 3pt 0; padding-left: 16pt; }
li { margin-bottom: 1pt; }
table { border-collapse: collapse; width: 100%; font-size: 11pt; line-height: 1.15; margin: 2pt 0 3pt 0;
        page-break-inside: auto; break-inside: auto; }
th, td { border: 0.75pt solid #888; padding: 2pt 4pt; vertical-align: top; line-height: 1.15; }
th { background: #f0e6e6; font-weight: bold; text-align: left; }
tr { page-break-inside: avoid; break-inside: avoid; }
thead { display: table-header-group; }
.blok { page-break-inside: auto; break-inside: auto; }
.yeni { page-break-before: always; break-before: page; }
tbody { page-break-inside: auto; break-inside: auto; }
.toc, .kapak table { page-break-inside: auto; break-inside: auto; }

code { font-family: Consolas, monospace; font-size: 11pt; line-height: 1.15; background: #f4f4f4; padding: 0 2pt; }
pre { font-family: Consolas, monospace; font-size: 11pt; line-height: 1.15; background: #1e1e1e;
      color: #e8e8e8; padding: 3pt 5pt; border-radius: 3pt; white-space: pre-wrap;
      margin: 2pt 0 3pt 0; page-break-inside: auto; break-inside: auto; orphans: 4; widows: 4; }
.ekran { border: 0.75pt solid #bbb; background: #fafafa; padding: 3pt 5pt; margin: 2pt 0 2pt 0;
         font-family: Consolas, monospace; font-size: 11pt; line-height: 1.15; white-space: pre-wrap;
         page-break-inside: avoid; }
.sayfa { page-break-after: always; }
.kapak { text-align: center; height: 245mm; position: relative; }
.kapak img.logo { width: 50mm; margin-top: 2mm; }
.kapak .uni { font-size: 15pt; font-weight: bold; margin-top: 6mm; }
.kapak .fak { font-size: 13.5pt; font-weight: bold; margin-top: 2mm; }
.kapak .ders { font-size: 13.5pt; font-weight: bold; margin-top: 6mm; }
.kapak .proje { font-size: 16pt; font-weight: bold; margin-top: 10mm; line-height: 1.25; }
.kapak .alt { font-size: 11pt; margin-top: 4mm; font-style: italic; }
.kapak table { width: 148mm; margin: 12mm auto 0 auto; font-size: 11pt; }
.kapak td { border: none; padding: 1.6pt 3pt; text-align: left; }
.kapak td.b { font-weight: bold; width: 34mm; }
.kapak td.i { width: 4mm; }

.icindekiler { page-break-after: always; }
.toc { width: 100%; border-collapse: collapse; margin: 4pt 0 0 0; font-size: 11pt; line-height: 1.15; }
.toc td { border: none; padding: 0.7pt 0; vertical-align: bottom; }
.toc td.bas { border-bottom: 0.4pt dotted #c9c9c9; }
.toc td.no { width: 14mm; text-align: right; }
.toc tr.d1 td { font-weight: bold; padding-top: 2.6pt; color: #8b1a1a; }
.toc tr.d2 td { padding-left: 8mm; }
"""


def blok(ad, bas, son, kacinci=0, menulu=False):
    """Konsol kaydindan isaretlere gore blok cikarir, HTML icin kacislar."""
    satirlar = (KAYIT / ad).read_text(encoding="utf-8", errors="replace").splitlines()
    i = None
    sayac = 0
    for k, satir in enumerate(satirlar):
        if bas in satir:
            if sayac == kacinci:
                i = k
                break
            sayac += 1
    if i is None:
        raise SystemExit("blok baslangici yok: %s / %s" % (ad, bas))
    j = i
    if not menulu:
        while j > 0 and not satirlar[j].startswith("Seciminiz:"):
            j -= 1
    k = len(satirlar) - 1
    for m in range(i, len(satirlar)):
        if son in satirlar[m]:
            k = m
            break
    return html.escape("\n".join(satirlar[j:k + 1]).strip())


def ekran(ad, bas, son, kacinci=0, menulu=False):
    return '<div class="ekran">%s</div>' % blok(ad, bas, son, kacinci, menulu)


def kod(metin):
    return "<pre>%s</pre>" % html.escape(metin.strip("\n"))


EK_B = []


def ek_b_ekle(baslik, *bloklar):
    """Konsol blogunu Ek B'ye kaydeder, govdede kisa bir yonlendirme birakir."""
    EK_B.append((baslik, bloklar))
    return "<p>Konsol çıktısı Ek B'de verilmiştir.</p>"


def kapak():
    return f"""
<div class="kapak">
  <img class="logo" src="file:///{LOGO.as_posix()}">
  <div class="uni">İSTANBUL RUMELİ ÜNİVERSİTESİ</div>
  <div class="fak">MÜHENDİSLİK VE DOĞA BİLİMLERİ FAKÜLTESİ</div>
  <div class="fak">YAPAY ZEKÂ VE MAKİNE ÖĞRENMESİ BÖLÜMÜ</div>
  <div class="ders">BLG205 NESNE TABANLI PROGRAMLAMAYA GİRİŞ</div>
  <div class="proje">Kişisel Gelir Gider ve<br>Bütçe Takip Sistemi</div>
  <div class="alt">Dönem Projesi · Final Raporu</div>
  <table>
    <tr><td class="b">Adı Soyadı</td><td class="i">:</td><td>Cengiz KILIÇ</td></tr>
    <tr><td class="b">Öğrenci No</td><td class="i">:</td><td>251205027</td></tr>
    <tr><td class="b">Bölümü</td><td class="i">:</td><td>Yapay Zekâ ve Makine Öğrenmesi</td></tr>
    <tr><td class="b">Ders</td><td class="i">:</td><td>BLG205 Nesne Tabanlı Programlamaya Giriş</td></tr>
    <tr><td class="b">Öğretim Üyesi</td><td class="i">:</td><td>Doç. Dr. Aykut Diker</td></tr>
    <tr><td class="b">Grup No</td><td class="i">:</td><td>— (bireysel proje)</td></tr>
    <tr><td class="b">Proje Türü</td><td class="i">:</td><td>Bireysel proje</td></tr>
    <tr><td class="b">Teslim Tarihi</td><td class="i">:</td><td>18.12.2026</td></tr>
  </table>
</div>
<div class="sayfa"></div>
"""


KOD_GOREV = {
    "app/Main.java": "Menü, kullanıcıdan veri okuma, try-catch ile hata yakalama, örnek veriler",
    "exception/GecersizTutarException.java": "Tutar sıfır veya eksi olduğunda fırlatılan özel istisna",
    "exception/KayitBulunamadiException.java": "Silinecek kayıt bulunamadığında fırlatılan özel istisna",
    "model/ButceHesabi.java": "Hesap sahibi, başlangıç bakiyesi, aylık limit kontrolü",
    "model/Gelir.java": "Gelir kaydı, kaynak alanı, bütçeye artı yönde etki",
    "model/Gider.java": "Gider kaydı, ödeme yöntemi, bütçeye eksi yönde etki",
    "model/Islem.java": "Soyut üst sınıf, ortak alanlar, iki soyut metot, Comparable ve Raporlanabilir",
    "model/Kategori.java": "Kategori adı ve türü (GELIR veya GIDER)",
    "model/Raporlanabilir.java": "Rapor satırı üreten arayüz, aylık raporda kullanılır",
    "model/SabitGider.java": "Sabit gider türü, ödeme günü alanı (otomatik aylık kayıt üretmez)",
    "service/ButceService.java": "Hesaplama, listeleme, silme, sıralama, raporlar, dosya aktarımı",
}


def kod_tablosu():
    """Kaynak dosyalari satir sayisi ve gorevleriyle listeler."""
    kok = KOK / "Kod" / "src"
    satirlar = []
    toplam = 0
    paketler = set()
    for yol in sorted(kok.rglob("*.java")):
        anahtar = yol.relative_to(kok).as_posix()
        paket = anahtar.split("/")[0]
        paketler.add(paket)
        adet = len(yol.read_text(encoding="utf-8").splitlines())
        toplam += adet
        satirlar.append(
            "<tr><td><code>%s</code></td><td>%s</td><td>%d</td><td>%s</td></tr>"
            % (anahtar, paket, adet, KOD_GOREV.get(anahtar, ""))
        )
    return (
        "<table><tr><th>Dosya</th><th>Paket</th><th>Satır</th><th>Görev</th></tr>%s"
        "<tr><th>Toplam</th><th>%d paket</th><th>%d</th><th>%d dosya</th></tr></table>"
        % ("".join(satirlar), len(paketler), toplam, len(satirlar))
    )


def govde():
    p = []
    p.append("<!--TOC-->")

    # ------------------------------------------------------------------ 1
    p.append("""
<h1>1. Problem Tanımı ve Kapsam</h1>
<h2>1.1 Problem ve amaç</h2>
<p>Bir öğrencinin aylık gelir ve giderlerini tek yerden izlemesi, bütçesinin aylık limiti aşıp
aşmadığını görmesi ve kayıtlarını kalıcı tutması için küçük bir konsol uygulaması geliştirildi.
Uygulama Java ile yazıldı ve BLG205 yönergesindeki sekiz zorunlu gereksinimi eksiksiz karşılar.
Kodun tamamı 11 dosya, 4 paket ve 881 satırdır. Satırlar tek işlem yapacak şekilde açıldı ve
her metot kısa Javadoc yorumuyla açıklandı. Hesaplama ve raporlar Main sınıfında değil, ButceService
sınıfındadır. Main yalnızca menüyü yazar, kullanıcıdan veri okur ve hata mesajını gösterir.</p>
<h2>1.2 Kullanım senaryoları</h2>
<table>
<tr><th>No</th><th>Senaryo</th><th>Beklenen sonuç</th></tr>
<tr><td>US1</td><td>Kullanıcı kayıtlı işlemleri listeler</td><td>Tüm gelir ve giderler numarası, tarihi, tutarı ve kategorisiyle görünür</td></tr>
<tr><td>US2</td><td>Kullanıcı bütçe özetini açar</td><td>Başlangıç bakiyesi, toplam gelir, toplam gider, net bakiye ve son ayın limit durumu görünür</td></tr>
<tr><td>US3</td><td>Kullanıcı yeni gelir veya gider ekler</td><td>Doğru girişte kayıt listeye eklenir, hatalı girişte kayıt eklenmez ve program çökmez</td></tr>
<tr><td>US4</td><td>Kullanıcı bir kaydı siler</td><td>Kayıt listeden çıkar, olmayan numarada hata mesajı görünür</td></tr>
<tr><td>US5</td><td>Kullanıcı kayıtları sıralar veya rapor açar</td><td>Tarihe ya da tutara göre sıralı liste, kategori özeti veya aylık rapor görünür</td></tr>
<tr><td>US6</td><td>Kullanıcı programdan çıkar</td><td>Kategoriler ve işlemler data/islemler.txt dosyasına yazılır</td></tr>
</table>
<h2>1.3 Temel işlevler</h2>
<table>
<tr><th>No</th><th>İşlev</th><th>Menü</th><th>Sınıf ve metot</th></tr>
<tr><td>F1</td><td>Kayıtları listeleme</td><td>1</td><td>ButceService.tumIslemleriListele</td></tr>
<tr><td>F2</td><td>Bütçe özeti ve aylık limit kontrolü</td><td>2</td><td>ButceService.butceOzeti, ButceHesabi.limitAsildiMi</td></tr>
<tr><td>F3</td><td>İşlem türü analizi (gelir, gider, sabit gider)</td><td>3</td><td>ButceService.tipAnalizi</td></tr>
<tr><td>F4</td><td>Gelir ekleme</td><td>4</td><td>Main.ekle, Gelir kurucusu</td></tr>
<tr><td>F5</td><td>Gider ve sabit gider ekleme</td><td>5</td><td>Main.ekle, Gider ve SabitGider kurucuları</td></tr>
<tr><td>F6</td><td>Kayıt silme</td><td>6</td><td>ButceService.islemSil</td></tr>
<tr><td>F7</td><td>Tarihe veya tutara göre sıralama</td><td>7</td><td>ButceService.sirala, Islem.compareTo</td></tr>
<tr><td>F8</td><td>Kategori özeti ve aylık rapor</td><td>8</td><td>ButceService.kategoriOzeti, aylikRapor</td></tr>
<tr><td>F9</td><td>Açılışta dosyadan yükleme, dosya yoksa örnek veri</td><td>—</td><td>ButceService.yukle, Main.ornekVerileriYukle</td></tr>
<tr><td>F10</td><td>Çıkışta dosyaya kaydetme</td><td>0</td><td>ButceService.kaydet</td></tr>
</table>
<h2>1.4 Kapsam ve sınırlar</h2>
<p>Uygulama tek kullanıcılı bir konsol programıdır, verilerini data/islemler.txt dosyasında tutar.
Grafik arayüz, veritabanı, çoklu kullanıcı ve giriş ekranı kapsam dışıdır. Tarih gg.aa.yyyy
biçiminde girilir ve LocalDate olarak saklanır, ay bilgisi YearMonth ile işlenir. Para birimi TL'dir ve
tutarlar iki basamakla yazılır. Program yalnızca JDK'nın standart kütüphanelerini kullanır.</p>
""")

    # ------------------------------------------------------------------ 2
    p.append("""
<h1>2. Sınıf Tasarımı</h1>
<h2>2.1 Tasarım yaklaşımı</h2>
<p>Proje dört pakete ayrıldı. <b>model</b> paketi veriyi ve doğrulamayı taşır: Islem, Gelir, Gider,
SabitGider, Kategori, ButceHesabi ve Raporlanabilir arayüzü. <b>exception</b> paketi iki özel
istisnayı içerir. <b>service</b> paketinde hesaplama, listeleme, raporlama ve dosya işlemleri
ButceService içinde toplandı. Doğrulama ve bütçe etkisi model sınıflarındadır. <b>app</b> paketinde yalnızca Main vardır. Dosya işlemleri için ayrı
bir sınıf açılmadı, böylece sınıf sayısı 11'de kaldı ve dosya biçimi tek yerde okunur.</p>
<h2>2.2 Sınıf ve arayüz tablosu</h2>
<table>
<tr><th>Sınıf veya arayüz</th><th>Tür</th><th>Paket</th><th>Sorumluluk</th></tr>
<tr><td>Islem</td><td>Soyut sınıf</td><td>model</td><td>Ortak alanlar, doğrulamalı setter, iki soyut metot, sıralama ve rapor satırı</td></tr>
<tr><td>Gelir</td><td>Sınıf</td><td>model</td><td>Kaynak alanı, bütçeye artı etki</td></tr>
<tr><td>Gider</td><td>Sınıf</td><td>model</td><td>Ödeme yöntemi alanı, bütçeye eksi etki</td></tr>
<tr><td>SabitGider</td><td>Sınıf</td><td>model</td><td>Gider'den türer, ödeme günü alanı ekler</td></tr>
<tr><td>Kategori</td><td>Sınıf</td><td>model</td><td>Kategori adı ve türü (GELIR veya GIDER)</td></tr>
<tr><td>ButceHesabi</td><td>Sınıf</td><td>model</td><td>Hesap sahibi, başlangıç bakiyesi, aylık limit</td></tr>
<tr><td>Raporlanabilir</td><td>Arayüz</td><td>model</td><td>raporSatiri() metodunu tanımlar</td></tr>
<tr><td>GecersizTutarException</td><td>İstisna</td><td>exception</td><td>Sıfır veya eksi tutar hatası</td></tr>
<tr><td>KayitBulunamadiException</td><td>İstisna</td><td>exception</td><td>Silinecek kayıt bulunamadı hatası</td></tr>
<tr><td>ButceService</td><td>Sınıf</td><td>service</td><td>Hesaplama, koleksiyonlar, raporlar, dosya okuma ve yazma</td></tr>
<tr><td>Main</td><td>Sınıf</td><td>app</td><td>Menü, kullanıcı girdisi, hata mesajı, örnek veriler</td></tr>
</table>
<h2>2.3 Kaynak dosyaları</h2>
<p>Aşağıdaki tablo, her kaynak dosyanın satır sayısını ve görevini gösterir. Toplam 881 satırın
668'ü çalışan koddur, 101'i açıklama ve Javadoc, 108'i boş satırdır. En uzun iki dosya ButceService
(270 satır) ve Main (194 satır) sınıflarıdır.</p>
""")
    p.append(kod_tablosu())
    p.append("""
<h2>2.4 Sınıflar arası ilişkiler</h2>
<p>Gelir ve Gider Islem'den türer, SabitGider ise Gider'den türer. Islem soyut olduğu için
doğrudan nesnesi üretilemez, ancak ArrayList&lt;Islem&gt; içinde üç alt sınıf birlikte tutulur.
Islem, Raporlanabilir ve Comparable&lt;Islem&gt; arayüzlerini uygular. ButceService bir ButceHesabi
ve bir ArrayList&lt;Islem&gt; tutar, kategorileri HashMap&lt;String, Kategori&gt; içinde saklar.
Main yalnızca ButceService'i kullanır. Ayrıntılı diyagram Ek A'da, UML.png dosyasında ve
sunumun 3. slaytındadır.</p>
""")

    # ------------------------------------------------------------------ 3
    p.append("""
<h1>3. Nesne Yönelimli Programlama İlkeleri</h1>
<h2>3.1 Yönerge gereksinimleri eşleştirmesi</h2>
<table>
<tr><th>Gereksinim</th><th>Nerede</th><th>Kanıt</th></tr>
<tr><td>En az 6 sınıf, private alanlar, doğrulamalı setter</td><td>11 dosya (10 sınıf, 1 arayüz)</td><td>Tüm alanlar private. setAciklama, setAd, setTutar, setTarih ve setTip hatalı değeri reddeder</td></tr>
<tr><td>static alan ve static metot</td><td>Islem, ButceService</td><td>Islem.sayac numara üretir, Islem.paraYaz tutarı biçimler, ButceService.DOSYA yolu tutar</td></tr>
<tr><td>Kalıtım, super, override, toString</td><td>Gelir, Gider, SabitGider</td><td>Kurucular super(...) çağırır. butceEtkisi, tip ve toString override edilir</td></tr>
<tr><td>Soyut sınıf, soyut metot, üst tipten liste</td><td>Islem, ButceService.islemler</td><td>butceEtkisi ve tip soyuttur. ArrayList&lt;Islem&gt; üç alt sınıfı birlikte tutar</td></tr>
<tr><td>Arayüz, Comparable ve Comparator</td><td>Raporlanabilir, Comparable&lt;Islem&gt;, Comparator</td><td>aylikRapor arayüzü kullanır, sirala Comparable ve Comparator ile sıralar</td></tr>
<tr><td>Özel istisna ve try-catch</td><td>exception paketi, Main</td><td>setTutar ve islemSil istisna fırlatır, Main yakalayıp mesaj yazar</td></tr>
<tr><td>ArrayList ve HashMap</td><td>ButceService</td><td>islemler ArrayList, kategoriler HashMap. Kategori araması anahtarla yapılır</td></tr>
<tr><td>Dosya işlemleri, dosya yoksa çökmez</td><td>ButceService.yukle, kaydet, Islem.dosyaSatiri</td><td>Dosya yoksa yukle false döner, Main örnek verileri yükler. Kayıt numarası dosyada saklanır, bozuk satır atlanır</td></tr>
<tr><td>Lambda ve en az 2 Stream işlemi</td><td>ButceService</td><td>toplamGelir, toplamGider, aylikGider, sonAy, tipAnalizi, sirala, kategoriOzeti, aylikRapor</td></tr>
<tr><td>Ek puan: JUnit birim testleri</td><td>test/ButceServiceTest.java</td><td>19 JUnit testi model, servis ve dosya işlemleri kurallarını doğrular</td></tr>
</table>
<h2>3.2 Kapsülleme ve doğrulamalı setter</h2>
<p>Islem sınıfındaki tüm alanlar private'tır. Kurucu, değerleri doğrudan atamak yerine setter
metotlarını çağırır. Böylece her kayıt aynı doğrulamadan geçer. Tutar sıfır, eksi, NaN veya sonsuz olamaz,
açıklama boş olamaz, tarih gg.aa.yyyy biçiminde ve takvimde geçerli olmalıdır. Numara üreten
static sayaç, bütün doğrulamalar tamamlanıp kayıt başarıyla eklenince getId çağrılarak artar. Hatalı girişte ve bozuk dosya satırında numara tüketilmez. Kayıt numarası dosyaya yazılır; açılışta en büyük geçerli numara okunur ve sayaç oradan devam eder. Sayaç sınırına ulaşılırsa yeni kayıt reddedilir, negatif numara üretilmez. Setter'lar
final olduğu için alt sınıflar doğrulamayı değiştiremez. Tarih LocalDate olarak saklanır.</p>
""")
    p.append(kod("""
public abstract class Islem implements Comparable<Islem>, Raporlanabilir {
    private static int sayac = 0;
    private int id;
    private String aciklama;
    private double tutar;
    public int getId() {
        if (id == 0) {
            if (sayac == Integer.MAX_VALUE) {
                throw new IllegalArgumentException("kayit numarasi siniri asildi.");
            }
            id = ++sayac;
        } else if (id > sayac) {
            sayac = id;
        }
        return id;
    }
    public final void setTutar(double tutar) throws GecersizTutarException {
        if (!(tutar > 0) || !Double.isFinite(tutar)) {
            throw new GecersizTutarException("tutar sifir veya eksi olamaz.");
        }
        this.tutar = tutar;
    }
}
"""))
    p.append("""
<p>Kategori sınıfı adın boş olmasını engeller, türü yalnızca GELIR veya GIDER kabul eder,
farklı değerde istisna fırlatır. Aşağıda setTip ve limitAsildiMi görülür. ButceHesabi kurucusu da
boş ad, boş numara, negatif bakiye ve sıfır limiti reddeder.</p>
""")
    p.append(kod("""
    public final void setTip(String tip) {
        if (tip == null) {
            throw new IllegalArgumentException("kategori tipi GELIR veya GIDER olmali.");
        }
        String buyuk = tip.trim().toUpperCase(Locale.ROOT);
        if (!buyuk.equals("GELIR") && !buyuk.equals("GIDER")) {
            throw new IllegalArgumentException("kategori tipi GELIR veya GIDER olmali.");
        }
        this.tip = buyuk;
    }
"""))
    p.append("""
<h2>3.3 Kalıtım, soyut sınıf ve çok biçimlilik</h2>
<p>Islem iki soyut metot tanımlar: butceEtkisi ve tip. Gelir, Gider ve SabitGider bu metotları
kendi davranışlarına göre doldurur. Gelir tutarı artı, Gider eksi olarak döndürür. SabitGider
Gider'den türer ve yalnızca tip ile toString davranışını değiştirir. Gider sınıfı Gelir ile aynı
yapıdadır, farkı odeme alanı ve eksi etkisidir. ButceService listesi
ArrayList&lt;Islem&gt; tipindedir, bu yüzden toplamlar ve raporlar tek bir döngüyle bütün türler
üzerinde çalışır. Aşağıdaki kodda alt sınıfların kurucuları super ile ortak alanları üst sınıfa
devreder. Gelir kaynak, Gider ödeme yöntemi boş olamaz. SabitGider ödeme gününü tarihten
alır, günün 1-31 arasında ve tarihteki günle aynı olduğunu doğrular. Sabit gider türü tanımlanır
ve ödeme günü saklanır, ancak otomatik aylık kayıt üretilmez. Her sınıf dosya satırını kendi ekAlan
metoduyla tamamlar; böylece kaydet sırasında instanceof zinciri gerekmez.</p>
""")
    p.append(kod("""
public class Gelir extends Islem {
    private String kaynak;
    public Gelir(String aciklama, double tutar, String tarih, Kategori kategori, String kaynak, int id)
            throws GecersizTutarException {
        super(aciklama, tutar, tarih, kategori, id);
        if (kaynak == null || kaynak.trim().isEmpty()) {
            throw new IllegalArgumentException("kaynak bos olamaz.");
        }
        this.kaynak = kaynak.trim();
    }
    @Override public double butceEtkisi() { return getTutar(); }
    @Override public String tip() { return "Gelir"; }
}
public class SabitGider extends Gider {
    @Override public String tip() { return "Sabit Gider"; }
}
"""))
    p.append("""
<p>Tür analizi, nesnelerin gerçek sınıfına instanceof ile bakar. SabitGider aynı zamanda bir Gider
olduğu için önce SabitGider sayılır, Gider sayımında SabitGider dışarıda bırakılır.</p>
""")
    p.append(kod("""
    public void tipAnalizi() {
        long gelir = islemler.stream().filter(i -> i instanceof Gelir).count();
        long sabit = islemler.stream().filter(i -> i instanceof SabitGider).count();
        long gider = islemler.stream().filter(i -> i instanceof Gider && !(i instanceof SabitGider)).count();
        System.out.println("Gelir: " + gelir + " | Gider: " + gider
                + " | Sabit gider: " + sabit + " | Toplam: " + islemler.size());
    }
"""))
    p.append("""
<h2>3.4 Arayüz ve sıralama</h2>
<p>Raporlanabilir arayüzü raporSatiri() metodunu tanımlar. Islem bu metodu gerçekleştirir, aylık
rapor ise listeyi doğrudan arayüz metoduyla satırlara çevirir. Islem ayrıca Comparable&lt;Islem&gt;
arayüzünü uygular ve compareTo tarihe göre sıralar. Tarihler LocalDate olarak karşılaştırılır,
aynı tarihte numara sıralamayı belirler. Tutara göre sıralama ise Comparator ile yapılır.</p>
""")
    p.append(kod("""
public interface Raporlanabilir {
    String raporSatiri();
}
    @Override
    public int compareTo(Islem diger) {
        int sonuc = tarih.compareTo(diger.tarih);
        if (sonuc != 0) return sonuc;
        return Integer.compare(id, diger.id);
    }
    public ArrayList<Islem> sirala(boolean tutaraGore) {
        if (tutaraGore) {
            return islemler.stream().sorted(Comparator.comparingDouble(Islem::getTutar).reversed())
                    .collect(Collectors.toCollection(ArrayList::new));
        }
        return islemler.stream().sorted().collect(Collectors.toCollection(ArrayList::new));
    }
"""))
    p.append("""
<h2>3.5 Özel istisnalar</h2>
<p>İki özel istisna sınıfı Exception'dan türer ve yalnızca mesaj taşır. GecersizTutarException
setTutar tarafından, KayitBulunamadiException islemSil tarafından fırlatılır. Silme işlemi
listede eşleşen kaydı bulursa siler ve döner, bulamazsa istisna fırlatır.</p>
""")
    p.append(kod("""
public class GecersizTutarException extends Exception {
    public GecersizTutarException(String mesaj) {
        super(mesaj);
    }
}
    public void islemSil(int id) throws KayitBulunamadiException {
        Iterator<Islem> gezen = islemler.iterator();
        while (gezen.hasNext()) {
            if (gezen.next().getId() == id) {
                gezen.remove();
                return;
            }
        }
        throw new KayitBulunamadiException("kayit bulunamadi: #" + id);
    }
"""))
    p.append("""
<h2>3.6 Koleksiyonlar</h2>
<p>İşlemler ArrayList&lt;Islem&gt; içinde ekleme sırasıyla tutulur. Kategoriler ise
HashMap&lt;String, Kategori&gt; içinde saklanır. anahtar metodu adın başındaki ve sonundaki
boşlukları atar, Türkçe büyük İ ve küçük ı harflerini i'ye çevirir, sonra Locale.ROOT ile küçük
harfe çevirir. Böylece KIRA, KİRA ve kıra aynı anahtarı üretir ve arama bulur. islemEkle,
kaydın türü ile kategorisinin tipinin uyumunu burada denetler.</p>
""")
    p.append(kod("""
    private ArrayList<Islem> islemler = new ArrayList<>();
    private HashMap<String, Kategori> kategoriler = new HashMap<>();
    private String anahtar(String ad) {
        return ad.trim().replace('\u0130', 'i').replace('\u0131', 'i').toLowerCase(Locale.ROOT);
    }
    public Kategori kategoriBul(String ad) {
        return ad == null ? null : kategoriler.get(anahtar(ad));
    }
    public void islemEkle(Islem i) {
        String beklenenTip = i instanceof Gelir ? "GELIR" : "GIDER";
        if (!i.getKategori().getTip().equals(beklenenTip)) {
            throw new IllegalArgumentException("kategori turu islem turune uygun degil.");
        }
        islemler.add(i);
    }
"""))
    p.append("""
<h2>3.7 Dosya işlemleri</h2>
<p>Dosya yolu ButceService içinde static sabit olarak tutulur. yukle metodu dosya yoksa false
döner, böylece program çökmez. Dosya varsa satırlar okunur ve ilk satırdaki UTF-8 BOM işareti
atılır. Önce bütün K satırları, sonra bütün I satırları işlenir, böylece kategori satırı kayıttan
sonra gelse de kayıt yüklenir. Her satır ayrı bir try-catch içinde işlenir; bozuk satır atlanır
ve sayılır, kullanıcıya toplam sayı uyarı olarak yazılır. I satırları islemSatiriOlustur yardımcı
metoduyla türüne göre Gelir, Gider veya SabitGider nesnesine çevrilir. Satırdaki id okunur ve
kayıt numarası korunur, sayaç en büyük numaraya ayarlanır. Tanınmayan türdeki, kategorisi
bulunmayan veya kategori türü uymayan satırlar da atlanır. kaydet metodu kategorileri K,
işlemleri I satırı olarak yazar; her kayıt kendi dosyaSatiri metodunu üretir. Dikey çizgi boşluğa
çevrilir, çünkü çizgi alan ayırıcıdır.</p>
""")
    p.append(kod("""
    public boolean yukle() {
        atlananSatir = 0;
        if (!Files.exists(Path.of(DOSYA))) return false;
        try {
            ArrayList<String> satirlar = new ArrayList<>(Files.readAllLines(Path.of(DOSYA)));
            for (String satir : satirlar) {
                if (satir.isBlank()) continue;
                try {
                    String[] parca = satir.split("\\|", -1);
                    if (parca[0].equals("K")) kategoriEkle(new Kategori(parca[1], parca[2]));
                } catch (Exception bozukSatir) {
                    atlananSatir++;
                }
            }
        } catch (IOException e) {
            System.out.println("Uyari: dosya okunamadi.");
        }
        return true;
    }
"""))
    p.append("""
<h2>3.8 Lambda ve Stream işlemleri</h2>
<p>Toplamlar, aylık gider, son ay, tür analizi, sıralama ve raporlar Stream API ile yazıldı.
Aşağıdaki tablo kullanılan işlemleri gösterir. Metotların tamamı ButceService içindedir.</p>
<table>
<tr><th>Metot</th><th>Stream işlemleri</th><th>Sonuç</th></tr>
<tr><td>toplamGelir</td><td>filter, mapToDouble, sum</td><td>Artı etkili kayıtların toplamı</td></tr>
<tr><td>toplamGider</td><td>filter, mapToDouble, sum</td><td>Eksi etkili kayıtların toplamı (düz sayı)</td></tr>
<tr><td>sonAy</td><td>map, max, orElse</td><td>Kayıtlardaki en son ay (MM.yyyy)</td></tr>
<tr><td>aylikGider</td><td>filter, mapToDouble, sum</td><td>Seçilen ayın gider toplamı</td></tr>
<tr><td>tipAnalizi</td><td>filter, count</td><td>Gelir, gider, sabit gider sayıları</td></tr>
<tr><td>sirala</td><td>sorted, collect</td><td>Tarihe veya tutara göre yeni liste</td></tr>
<tr><td>kategoriOzeti</td><td>collect, groupingBy, summingDouble</td><td>Kategori adına göre toplam tutar</td></tr>
<tr><td>aylikRapor</td><td>filter, sorted, map, collect</td><td>Ayın rapor satırları</td></tr>
</table>
""")
    p.append(kod("""
    public double toplamGelir() {
        return islemler.stream().filter(i -> i.butceEtkisi() > 0)
                .mapToDouble(Islem::butceEtkisi).sum();
    }
    public double toplamGider() {
        return islemler.stream().filter(i -> i.butceEtkisi() < 0)
                .mapToDouble(i -> -i.butceEtkisi()).sum();
    }
    public String sonAy() {
        YearMonth enSon = islemler.stream().map(i -> i.ayDegeri())
                .max(Comparator.naturalOrder()).orElse(VARSAYILAN_AY);
        return enSon.format(AY_BICIM);
    }
"""))

    # ------------------------------------------------------------------ 4
    p.append("""
<h1>4. İstisna Yönetimi</h1>
<p>Programda hatalı girişler ve olmayan kayıtlar istisna ile yönetilir. Özel istisnalar model ve
service katmanında fırlatılır, Main sınıfı bunları yakalayıp kullanıcıya kısa bir mesaj yazar.
Hiçbir hata programı sonlandırmaz, kayıt eklenmez veya silinmez.</p>
<table>
<tr><th>Durum</th><th>Fırlatan</th><th>Yakalayan</th><th>Mesaj</th></tr>
<tr><td>Tutar sıfır veya eksi</td><td>Islem.setTutar</td><td>Main.ekle</td><td>Hata: tutar sifir veya eksi olamaz. Kayit eklenmedi.</td></tr>
<tr><td>Tutar sayı değil</td><td>Main.tutarCoz (NumberFormatException)</td><td>Main.ekle</td><td>Hata: tutar sayi olmali. Kayit eklenmedi.</td></tr>
<tr><td>Tarih biçimi veya takvim hatası</td><td>Islem.setTarih</td><td>Main.ekle</td><td>Hata: tarih gg.aa.yyyy biciminde olmali. Kayit eklenmedi.</td></tr>
<tr><td>Açıklama boş</td><td>Islem.setAciklama</td><td>Main.ekle</td><td>Hata: aciklama bos olamaz. Kayit eklenmedi.</td></tr>
<tr><td>Kategori bulunamadı</td><td>Main.ekle</td><td>Main.ekle</td><td>Hata: kategori bulunamadi. Kayit eklenmedi.</td></tr>
<tr><td>Kategori türü işlem türüne uymuyor</td><td>ButceService.islemEkle</td><td>Main.ekle</td><td>Hata: kategori turu islem turune uygun degil. Kayit eklenmedi.</td></tr>
<tr><td>Silinecek kayıt yok</td><td>ButceService.islemSil</td><td>Main.main</td><td>Hata: kayit bulunamadi: #99</td></tr>
<tr><td>Numara sayı değil</td><td>Integer.parseInt</td><td>Main.main</td><td>Hata: sayi girin.</td></tr>
<tr><td>Dosya okunamaz veya yazılamaz</td><td>Files işlemleri</td><td>ButceService.yukle, kaydet</td><td>Uyari: dosya okunamadi. / Uyari: dosyaya yazilamadi.</td></tr>
<tr><td>Kaynak veya ödeme boş</td><td>Gelir, Gider kurucusu</td><td>Main.ekle</td><td>Hata: kaynak bos olamaz. / Hata: odeme yontemi bos olamaz. Kayit eklenmedi.</td></tr>
<tr><td>Kategori adı veya tipi geçersiz</td><td>Kategori.setAd, setTip</td><td>ButceService.yukle</td><td>Bozuk satır atlanır, atlanan satır sayısı uyarıyla yazılır.</td></tr>
<tr><td>Ödeme günü 1-31 dışında veya tarihle uyuşmuyor</td><td>SabitGider kurucusu</td><td>ButceService.yukle</td><td>Bozuk satır atlanır.</td></tr>
<tr><td>Ay biçimi geçersiz (13.2026)</td><td>ButceService.ayCoz</td><td>Main.main</td><td>Hata: ay MM.yyyy biciminde olmali.</td></tr>
<tr><td>Dosyada bozuk veya türü uyumsuz satır</td><td>ButceService.yukle</td><td>Main.main</td><td>Uyari: N satir okunamadi, atlandi.</td></tr>
</table>
<p>Main döngüsünde menü seçimine göre çalışan switch bloğu tek bir try içindedir. NumberFormatException,
KayitBulunamadiException ve IllegalArgumentException burada yakalanır. Ekleme işlemi kendi
try-catch bloğuna sahiptir, çünkü tutar, tarih, kategori ve tür hataları kayıt eklenmeden orada
sonlanır. tutarCoz virgülü ondalık ayırıcı sayar. Virgül yoksa ilk grubu sıfırla başlamayan nokta + üç haneli kalıp binlik ayırıcıdır. Kategori
türü uyumunu Main değil servisteki islemEkle denetler; böylece dosyadan yüklemede de aynı kural
geçerlidir. Sıralama alt menüsünde geçersiz seçim "Gecersiz secim." yazar. Aylık raporda ay
MM.yyyy biçiminde değilse "Hata: ay MM.yyyy biciminde olmali." yazar; geçerli ayda kayıt yoksa
"Bu ayda kayit yok." yazar. Dosyada hiç kategori yoksa Main örnek verileri yükler ve "Kategori
bulunamadi, ornek veriler yuklendi." yazar.</p>
""")
    p.append(kod("""
try {
    switch (secim) {
        case "4" -> ekle(servis, g, true);
        case "5" -> ekle(servis, g, false);
        case "6" -> sil(servis, g);
        default -> System.out.println("Gecersiz secim. Menudeki bir numarayi girin.");
    }
} catch (NumberFormatException e) {
    System.out.println("Hata: sayi girin.");
} catch (KayitBulunamadiException e) {
    System.out.println("Hata: " + e.getMessage());
} catch (IllegalArgumentException e) {
    System.out.println("Hata: " + e.getMessage());
}
"""))
    p.append(kod("""
} catch (NumberFormatException e) {
    System.out.println("Hata: tutar sayi olmali. Kayit eklenmedi.");
} catch (GecersizTutarException | IllegalArgumentException e) {
    System.out.println("Hata: " + e.getMessage() + " Kayit eklenmedi.");
}
"""))

    # ------------------------------------------------------------------ 5
    p.append("""
<h1>5. Dosya Biçimi ve Veri Saklama</h1>
<p>Veriler data/islemler.txt dosyasında düz metin olarak tutulur. Her satır bir kayıttır, alanlar
dikey çizgi ile ayrılır. İlk harf satırın türünü belirtir: K kategori, I işlem. Program açılışta
dosyayı okur, çıkışta baştan yazar.</p>
<table>
<tr><th>Satır</th><th>Biçim</th><th>Örnek</th></tr>
<tr><td>Kategori</td><td>K|ad|tip</td><td>K|Maas|GELIR</td></tr>
<tr><td>Gelir</td><td>I|id|Gelir|aciklama|tutar|tarih|kategori|kaynak</td><td>I|2|Gelir|Burs|6000.0|05.11.2026|Burs|Burs</td></tr>
<tr><td>Gider</td><td>I|id|Gider|aciklama|tutar|tarih|kategori|odeme</td><td>I|6|Gider|Java kitabi|580.0|14.11.2026|Market|Nakit</td></tr>
<tr><td>Sabit Gider</td><td>I|id|Sabit Gider|aciklama|tutar|tarih|kategori|odeme|gun</td><td>I|3|Sabit Gider|Ev kirasi|12500.0|05.11.2026|Kira|Havale|5</td></tr>
</table>
<p>Dosya yoksa yukle metodu false döner ve Main beş kategori ile altı örnek kayıt yükler. Kayıt
numarası id alanında dosyaya yazılır, açılışta geri okunur; sayaç en büyük numaradan devam eder.
Böylece silme sonrasında numaralar kaymaz. Dosyada bir satır bozuksa yalnızca o satır atlanır,
diğer kayıtlar yüklenir ve atlanan satır sayısı ekrana uyarı olarak yazılır. Kaydetme sırasında
kategoriler önce, işlemler sonra yazılır. Açıklamadaki dikey çizgi boşluğa çevrilir. Tutar, nokta
ayırıcı ile ve Locale.ROOT kullanılarak yazılır, böylece farklı bilgisayarlarda biçim değişmez.</p>
<h3>Örnek dosya içeriği</h3>
<pre>K|Maas|GELIR
K|Burs|GELIR
K|Kira|GIDER
K|Fatura|GIDER
K|Market|GIDER
I|1|Gelir|Proje geliri|32000.0|01.11.2026|Maas|Serbest
I|2|Gelir|Burs|6000.0|05.11.2026|Burs|Burs
I|3|Sabit Gider|Ev kirasi|12500.0|05.11.2026|Kira|Havale|5
I|4|Sabit Gider|Internet faturasi|650.0|10.11.2026|Fatura|Otomatik odeme|10
I|5|Gider|Market alisverisi|2450.0|12.11.2026|Market|Kredi karti
I|6|Gider|Java kitabi|580.0|14.11.2026|Market|Nakit</pre>
""")

    # ------------------------------------------------------------------ 6
    p.append("""
<h1>6. Ekran Görüntüleri</h1>
<p>Aşağıdaki bloklar programın gerçek çalışmasından alınmıştır. Her oturum örnek veriyle başlar,
kullanıcının yazdığı değerler istemlerin yanında görünür. Menü tek satırdır: 1 Listele, 2 Özet,
3 Tür analizi, 4 Gelir ekle, 5 Gider ekle, 6 Sil, 7 Sırala, 8 Raporlar, 0 Çıkış. Bazı özelliklerin
tam konsol çıktısı Ek B'de verilmiştir.</p>
<h2>6.1 Menü ve kayıtlı işlemler</h2>
<p>Açılışta dosyadaki altı kayıt yüklenir. Listele seçeneği her kaydı numarası, tarihi, türü,
tutarı, kategorisi ve ek alanıyla yazar.</p>
""")
    p.append(ekran("e.txt", "1) Listele", "Toplam kayit", menulu=True))
    p.append("""
<h2>6.2 Bütçe özeti</h2>
<p>Özet, başlangıç bakiyesini, toplam geliri, toplam gideri, net bakiyeyi ve kayıtlardaki en son
ayın giderini aylık limitle karşılaştırır.</p>
""")
    p.append(ekran("e.txt", "BUTCE OZETI", "Limit durumu"))
    p.append("""
<h2>6.3 Tür analizi</h2>
<p>Kayıtlar gerçek sınıflarına göre sayılır. Sabit giderler ayrı sayılır, gider sayısına eklenmez.</p>
""")
    p.append(ekran("e.txt", "Gelir: 2", "Gelir: 2"))
    p.append("""
<h2>6.4 Gelir ekleme</h2>
<p>Kullanıcı 4 seçeneğiyle gelir ekler. Kategoriler listelenir. Tutar virgülle de yazılabilir,
noktalı binlik ayırıcı da kabul edilir: 1.500 yazılınca 1500 TL kaydedilir. Kayıt eklenince
numarası bildirilir.</p>
""")
    p.append(ek_b_ekle("Gelir ekleme (6.4)", ("a.txt", "YENI GELIR", "Kayit eklendi")))
    p.append("""
<h2>6.5 Gider ekleme</h2>
<p>Gider eklemede kaynak yerine ödeme yöntemi istenir. Sonra "Sabit gider mi? (e/h)" sorusu
gelir. h denirse Gider, e denirse SabitGider nesnesi eklenir; ödeme günü tarihten alınır. Sabit gider
her ay otomatik oluşturulmaz, ödeme günü yalnızca kayıtta saklanır. Tutarda 1.500 gibi noktalı
binlik ayırıcı da 1500 olarak okunur.</p>
""")
    p.append(ek_b_ekle("Gider ekleme (6.5)", ("b.txt", "YENI GIDER", "Kayit eklendi")))
    p.append("""
<h2>6.6 Hatalı tutar: sıfır</h2>
<p>Sıfır tutar setTutar içinde GecersizTutarException fırlatır. Kayıt eklenmez, program çalışmaya
devam eder.</p>
""")
    p.append(ekran("d.txt", "YENI GELIR", "Hata: tutar"))
    p.append("""
<h2>6.7 Hatalı tutar: sayı değil</h2>
<p>Sayı olmayan tutar Double.parseDouble içinde NumberFormatException üretir ve ayrı bir mesajla
yakalanır.</p>
""")
    p.append(ekran("c.txt", "YENI GELIR", "Hata: tutar"))
    p.append("""
<h2>6.8 Yanlış kategori türü</h2>
<p>Gelir kaydına gider kategorisi seçilirse tür uyuşmazlığı reddedilir.</p>
""")
    p.append(ekran("f.txt", "YENI GELIR", "Hata: kategori"))
    p.append("""
<h2>6.9 Hatalı tarih</h2>
<p>Takvimde olmayan 31.02.2026 tarihi LocalDate tarafından reddedilir.</p>
""")
    p.append(ekran("h.txt", "YENI GELIR", "Hata: tarih"))
    p.append("""
<h2>6.10 Kayıt silme</h2>
<p>Numarası verilen kayıt bulunur ve silinir.</p>
""")
    p.append(ekran("k.txt", "Silinecek numara", "Kayit silindi."))
    p.append("""
<h2>6.11 Olmayan kaydı silme</h2>
<p>Listede olmayan numara için KayitBulunamadiException fırlatılır ve mesajı yazılır.</p>
""")
    p.append(ekran("k.txt", "Silinecek numara", "Hata: kayit", 1))
    p.append("""
<h2>6.12 Sayı olmayan numara</h2>
<p>Silme numarası sayı değilse NumberFormatException yakalanır.</p>
""")
    p.append(ekran("k.txt", "Silinecek numara", "Hata: sayi", 2))
    p.append("""
<h2>6.13 Tutara göre sıralama</h2>
<p>7 seçeneğinde 2 girilirse kayıtlar tutara göre büyükten küçüğe sıralanır. Sıralama Comparator
ile yapılır, asıl liste değişmez.</p>
""")
    p.append(ek_b_ekle("Tutara göre sıralama (6.13)", ("i.txt", "1) Tarih 2) Tutar: ", "#6 | 14.11.2026", 0)))
    p.append("""
<h2>6.14 Tarihe göre sıralama</h2>
<p>1 girilirse kayıtlar tarihe göre eskiden yeniye sıralanır. Aynı tarihte numara sıralamayı belirler.</p>
""")
    p.append(ek_b_ekle("Tarihe göre sıralama (6.14)", ("i.txt", "1) Tarih 2) Tutar: ", "#6 | 14.11.2026", 1)))
    p.append("""
<h2>6.15 Kategori özeti</h2>
<p>8 seçeneğinde 1 girilirse her kategorinin toplam tutarı yazılır. Toplamlar Stream ile
groupingBy ve summingDouble kullanılarak hesaplanır.</p>
""")
    p.append(ek_b_ekle("Kategori özeti (6.15)", ("j.txt", "1) Kategori ozeti 2) Aylik rapor: ", "Kira:", 0)))
    p.append("""
<h2>6.16 Aylık rapor</h2>
<p>8 seçeneğinde 2 girilirse ay istenir ve o aya ait kayıtlar tarih sırasıyla rapor satırı olarak
yazılır. Rapor satırı Raporlanabilir arayüzünden gelir.</p>
""")
    p.append(ek_b_ekle("Aylık rapor (6.16)", ("j.txt", "1) Kategori ozeti 2) Aylik rapor: ", "Java kitabi", 1)))
    p.append("""
<h2>6.17 Dosya yokken açılış</h2>
<p>Veri dosyası silinmişse program çökmez, örnek verileri yükler ve kullanıcıyı bilgilendirir.</p>
""")
    p.append(ek_b_ekle("Dosya yokken açılış (6.17)", ("m.txt", "Veri dosyasi bulunamadi", "Veri dosyasi bulunamadi"), ("m.txt", "KAYITLI ISLEMLER", "Toplam kayit")))
    p.append("""
<h2>6.18 Geçersiz menü seçimi</h2>
<p>Menüde olmayan bir numara girilirse uyarı yazılır ve menü yeniden gösterilir.</p>
""")
    p.append(ekran("n.txt", "Gecersiz secim", "Gecersiz secim"))
    # ------------------------------------------------------------------ 7
    p.append("""
<h1>7. Karşılaşılan Sorunlar ve Çözümler</h1>
<table>
<tr><th>No</th><th>Sorun</th><th>Çözüm</th></tr>
<tr><td>1</td><td>İlk sürüm 12 dosya ve 1441 satırdı, satırlar çok sıkışıktı</td><td>Dosya işlemleri ButceService içine alındı, raporlar sadeleştirildi, satırlar tek işlem yapacak şekilde açıldı, Javadoc yorumları eklendi, kod 11 dosya ve 881 satır oldu</td></tr>
<tr><td>2</td><td>Tarih yalnızca biçimle denetlenince 31.02.2026 kabul ediliyordu</td><td>setTarih, LocalDate.parse ile STRICT çözümleme yapar, takvimde olmayan tarihi reddeder</td></tr>
<tr><td>3</td><td>Aynı tarihli kayıtlarda sıralama kararsızdı</td><td>compareTo önce LocalDate tarihini, eşitlikte numarayı karşılaştırır</td></tr>
<tr><td>4</td><td>SabitGider aynı zamanda Gider olduğu için tür analizinde iki kez sayılabilirdi</td><td>SabitGider önce sayılır, Gider sayımında SabitGider dışarıda bırakılır</td></tr>
<tr><td>5</td><td>Kategori araması büyük küçük harfe duyarlıydı</td><td>anahtar metodu trim, İ/ı çevirisi ve Locale.ROOT ile küçük harf uygular</td></tr>
<tr><td>6</td><td>Veri dosyası yokken program hata veriyordu</td><td>yukle false döner, Main örnek verileri yükler</td></tr>
<tr><td>7</td><td>Tek bozuk satır bütün dosyanın yüklenmesini engelliyordu</td><td>Her satır ayrı try-catch içinde işlenir, bozuk satır atlanır</td></tr>
<tr><td>8</td><td>Açıklama, kaynak veya ödeme yöntemindeki dikey çizgi dosya biçimini bozuyordu</td><td>kaydet sırasında açıklama, kaynak ve ödemede çizgi boşluğa çevrilir</td></tr>
<tr><td>9</td><td>Tutar biçimi yerel ayara bağlıydı, virgül ve nokta karışıyordu; 1.500 girilince 1,50 TL, 0.500 girilince 500 TL kaydediliyordu</td><td>tutarCoz virgülü ondalık ayırıcı sayar, ilk grubu sıfırla başlamayan nokta + üç haneli kalıbı binlik ayırıcı olarak siler; yazarken Locale.ROOT kullanılır</td></tr>
<tr><td>10</td><td>Hatalı girişte ve bozuk dosyada numara tüketiliyordu</td><td>Otomatik numara ilk getId çağrısında atanır, numara yalnızca başarılı eklemede kaydedilir, başarısız giriş ve bozuk dosya satırı numara tüketmez</td></tr>
<tr><td>11</td><td>Girdi akışı bitince döngü sonsuz çalışıyordu</td><td>hasNextLine kontrolü vardır, çıkışta kayıtlar dosyaya yazılır</td></tr>
<tr><td>12</td><td>Menüde sayı olmayan giriş programı çökertiyordu</td><td>NumberFormatException yakalanır ve kısa mesaj yazılır</td></tr>
<tr><td>13</td><td>Ay sıralaması metin olarak yapılınca Aralık 2025 kaydı Ocak 2026'dan sonra görünüyordu</td><td>Tarih LocalDate olarak saklanır, sonAy YearMonth akışıyla en büyük ayı bulur ve MM.yyyy biçiminde yazar</td></tr>
<tr><td>14</td><td>Kategori adı veya tipi geçersiz olduğunda setter sessizce geçiyor, null tip sonradan hataya yol açabiliyordu</td><td>setAd ve setTip geçersiz değerde IllegalArgumentException fırlatır, yukle bozuk satırı atlar</td></tr>
<tr><td>15</td><td>Tutar Infinity kabul ediliyordu</td><td>setTutar Double.isFinite kontrolüyle sonsuz ve NaN değerleri reddeder</td></tr>
<tr><td>16</td><td>Boş kaynak, boş ödeme veya 0/32 ödeme günü kabul ediliyordu</td><td>Gelir, Gider ve SabitGider kurucuları bu değerleri reddeder</td></tr>
<tr><td>17</td><td>Türkçe klavyede kategori adı büyük yazılınca (KIRA, KİRA) bulunamıyordu</td><td>anahtar metodu İ ve ı harflerini i'ye çevirip küçük harfe çevirir</td></tr>
<tr><td>18</td><td>ButceHesabi kurucusu geçersiz ad, negatif bakiye veya sıfır limiti kabul ediyordu</td><td>Kurucu bu değerleri IllegalArgumentException ile reddeder, değerler Main içinde sabit olduğu için kullanıcı akışı değişmez</td></tr>
<tr><td>19</td><td>Menüden sabit gider eklenemiyordu</td><td>Gider eklemede "Sabit gider mi? (e/h)" sorusu eklendi, ödeme günü tarihten türetilir</td></tr>
<tr><td>20</td><td>Kayıt numaraları her açılışta yeniden veriliyordu, silme sonrası numaralar kayıyordu</td><td>id dosyaya yazılır, yüklemede korunur, sayaç en büyük id'ye ayarlanır</td></tr>
<tr><td>21</td><td>Kategori türü ile işlem türü uyumu yalnızca menüde denetleniyordu, dosyadan yüklerken denetlenmiyordu</td><td>islemEkle tür uyumunu serviste denetler, yüklemede uyumsuz satır atlanır</td></tr>
<tr><td>22</td><td>Bozuk dosya satırları sessizce atlanıyordu</td><td>Atlanan satırlar sayılır ve "Uyari: N satir okunamadi, atlandi." yazılır</td></tr>
<tr><td>23</td><td>Aylık raporda ay doğrulanmıyordu, 13.2026 "kayıt yok" diyordu</td><td>ayCoz YearMonth.parse ile STRICT doğrulama yapar, hatada "Hata: ay MM.yyyy biciminde olmali." yazar</td></tr>
<tr><td>24</td><td>SabitGider günü tarihle çelişebiliyordu</td><td>Gün tarihten alınır, kurucu günün 1-31 arasında ve tarihteki günle aynı olduğunu doğrular</td></tr>
<tr><td>25</td><td>Windows konsolunda Türkçe açıklama bozuk kaydediliyordu</td><td>Main, System.console() varsa konsolun kendi kodlamasını kullanır, yönlendirilmiş akışta her zaman UTF-8 okur</td></tr>
<tr><td>26</td><td>Çok büyük kayıt numarası otomatik numarayı negatife taşırıyordu</td><td>getId, sayaç Integer.MAX_VALUE değerindeyse IllegalArgumentException fırlatır, negatif numara üretilmez</td></tr>
</table>
<p>Son kontrolde ayrıca eksi net bakiye işareti, dikey çizgi bozulması, BOM ve sonradan gelen kategoriler,
boş ay raporu, geçersiz sıralama seçimi, 0.500 tutar hatası, yazma hatası mesajı, geçersiz kayıt
numaraları, bozuk dosyadaki geçersiz kaydın sayacı büyütmesi ve Windows konsolunda Türkçe girişin
bozulması düzeltildi.</p>
""")

    # ------------------------------------------------------------------ 8
    p.append("""
<h1>8. Grup İçi İş Bölümü</h1>
<p>Proje bireysel olarak hazırlandı. Aşağıdaki tablo yapılan işleri ve sorumluyu gösterir.</p>
<table>
<tr><th>Görev</th><th>Sorumlu</th><th>Açıklama</th></tr>
<tr><td>Gereksinim analizi ve tasarım</td><td>Cengiz Kılıç 251205027</td><td>Senaryolar, sınıf listesi, paket yapısı, UML diyagramı</td></tr>
<tr><td>Model sınıfları</td><td>Cengiz Kılıç 251205027</td><td>Islem, Gelir, Gider, SabitGider, Kategori, ButceHesabi, Raporlanabilir</td></tr>
<tr><td>İstisnalar</td><td>Cengiz Kılıç 251205027</td><td>GecersizTutarException, KayitBulunamadiException</td></tr>
<tr><td>Hesaplama, raporlar ve dosya</td><td>Cengiz Kılıç 251205027</td><td>ButceService, yukle ve kaydet metotları</td></tr>
<tr><td>Kullanıcı arayüzü</td><td>Cengiz Kılıç 251205027</td><td>Main menüsü, ekleme, silme, rapor akışı, örnek veriler</td></tr>
<tr><td>Test ve doğrulama</td><td>Cengiz Kılıç 251205027</td><td>14 konsol oturumu, 64 kullanıcı senaryosu, 19 JUnit testi, hatalı girişler, dosya yok</td></tr>
<tr><td>Rapor ve sunum</td><td>Cengiz Kılıç 251205027</td><td>Rapor.pdf, Sunum.pptx, konuşma metni, soru-cevap</td></tr>
</table>
""")

    # ------------------------------------------------------------------ 9
    p.append("""
<h1>9. Yapay Zekâ Kullanım Beyanı ve Kaynakça</h1>
<h2>9.1 Yapay zekâ kullanım beyanı</h2>
<p>Bu projede yapay zekâ araçları şu bölümlerde ve amaçlarla kullanılmıştır:</p>
<ul>
<li><b>ChatGPT:</b> konu seçimi, fikir alma ve ilk sınıf taslağı.</li>
<li><b>Freebuff kodlama asistanı:</b> kod ve belgelerin düzenlenmesi, hataların bulunması, testler, rapor, sunum ve UML betikleri.</li>
<li><b>Claude:</b> teslim öncesi bağımsız kod incelemesi ve öneri listesi.</li>
</ul>
<p>Kod 64 kullanıcı senaryosu, 14 konsol oturumu ve 19 JUnit testiyle doğrulanmıştır. Kanıtlar
paketteki test/konsol_kayitlari/ klasöründe ve test/junit_sonuc.txt dosyasındadır. Anlaşılması ve
savunulması öğrenciye aittir.</p>
<h2>9.2 Kaynakça</h2>
<ol>
<li>BLG205 Nesne Tabanlı Programlamaya Giriş ders slaytları, hafta 1-15, İstanbul Rumeli Üniversitesi, 2026.</li>
<li>BLG205 Dönem Projesi Yönergesi, 2026.</li>
<li>Oracle. <i>Java SE Documentation</i>, docs.oracle.com/javase.</li>
<li>Oracle. <i>Java Language Specification</i>, bölüm 8 ve bölüm 11.</li>
<li>Gamma, E. ve ark. <i>Design Patterns</i>, Addison-Wesley, 1994. Kavram için başvuruldu.</li>
<li>Proje deposu, github.com/turuncuzebra/blg205-butce-takip (herkese açık).</li>
</ol>
""")
    return "\n".join(p)


BASLIK_DESEN = re.compile(r"<h([12])[^>]*>(.*?)</h\1>", re.S)


def sadelestir(metin):
    """Etiketleri temizler, bosluklari tek bosluga indirir."""
    metin = re.sub(r"<[^>]+>", "", metin)
    metin = unicodedata.normalize("NFKC", html.unescape(metin)).replace("\u00ad", "").replace("\xa0", " ")
    return re.sub(r"\s+", " ", metin).strip()


def baslik_listesi(html_metni):
    """Icindekiler icin h1 ve h2 basliklarini sirayla toplar."""
    liste = []
    for bulunan in BASLIK_DESEN.finditer(html_metni):
        ham = bulunan.group(2).split("<span")[0]
        metin = sadelestir(ham)
        if metin and metin != "İçindekiler":
            liste.append((int(bulunan.group(1)), metin))
    return liste


def icindekiler_html(basliklar, sayfalar):
    """Baslik ve sayfa numaralarindan icindekiler tablosu uretir."""
    satirlar = []
    for seviye, metin in basliklar:
        no = sayfalar.get(metin, "")
        satirlar.append(
            '<tr class="d%d"><td class="bas">%s</td><td class="no">%s</td></tr>'
            % (seviye, html.escape(metin), no)
        )
    return (
        '<div class="icindekiler"><h1 class="tocbaslik">İçindekiler</h1>'
        '<table class="toc">%s</table></div>' % "\n".join(satirlar)
    )


BLOK_DESEN = re.compile(
    r"(<h[12][^>]*>[^<]*</h[12]>)"
    r"((?:\s*<p[^>]*>(?:(?!</p>)(?!<h[12])(?!<table).)*</p>)?)"
    r"(\s*<table>.*?</table>)",
    re.S,
)


def blok_sar(html_metni):
    """Baslik, aciklamasi ve tablosunu tek blok yapar."""
    def sar(b):
        return '<div class="blok">%s%s%s</div>' % (b.group(1), b.group(2), b.group(3))

    return BLOK_DESEN.sub(sar, html_metni)


def tablo_duzenle(html_metni):
    """Ilk satiri baslik olan tabloyu thead ve tbody olarak ayirir."""
    def isle(bulunan):
        govde = bulunan.group(1)
        ilk = re.search(r"<tr[^>]*>.*?</tr>", govde, re.S)
        if not ilk or "<th" not in ilk.group(0):
            return bulunan.group(0)
        bas = ilk.group(0)
        kalan = govde[govde.index(bas) + len(bas):]
        return "<table><thead>%s</thead><tbody>%s</tbody></table>" % (bas, kalan)

    return blok_sar(re.sub(r"<table>(.*?)</table>", isle, html_metni, flags=re.S))


def pdf_bas(html_metni, ham):
    """HTML'i Chrome ile A4 PDF'e basar, ham dosya yolunu dondurur."""
    html_metni = tablo_duzenle(html_metni)
    gecici = KOK / "00_Kapak/_rapor.html"
    gecici.write_text(html_metni, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                    "--user-data-dir=" + os.environ.get("TEMP", ".") + "/chr_rapor",
                    "--no-pdf-header-footer", "--print-to-pdf=" + str(ham),
                    "file:///" + gecici.as_posix()], capture_output=True, timeout=180)
    gecici.unlink(missing_ok=True)
    if not ham.exists():
        raise SystemExit("HATA: PDF uretilemedi")
    return ham


def sayfa_bul(ham, basliklar):
    """Her basligin ilk gorundugu fiziksel sayfa indeksini bulur, kapak 0 sayilir."""
    from pypdf import PdfReader
    okuyucu = PdfReader(str(ham))
    sayfalar = [sadelestir(sayfa.extract_text() or "") for sayfa in okuyucu.pages]
    atla = {i for i, metin in enumerate(sayfalar) if metin.startswith("İçindekiler")}
    sonuc = {}
    for _, baslik in basliklar:
        aranan = baslik[:48]
        for i in range(1, len(sayfalar)):
            if i in atla:
                continue
            if aranan in sayfalar[i]:
                sonuc[baslik] = i
                break
        else:
            raise SystemExit("Baslik sayfada bulunamadi: %s" % baslik)
    return sonuc


def ek_b_html():
    """Ek B: govdeden tasinan konsol ciktilari."""
    if not EK_B:
        return ""
    parca = ['<h1>Ek B. Konsol Çıktıları</h1>',
             '<p>Bu ek, raporun 6. bölümünde kısaca anlatılan bazı özelliklerin tam konsol '
             'çıktılarını içerir. Çıktılar programın gerçek çalışmasından alınmıştır.</p>']
    for sira, (baslik, bloklar) in enumerate(EK_B, 1):
        parca.append('<h2>B.%d %s</h2>' % (sira, html.escape(baslik)))
        for blok_arg in bloklar:
            parca.append(ekran(*blok_arg))
    return "\n".join(parca)


def ek_b_pdf():
    """Ek B HTML'ini ayni CSS ile PDF'e basar."""
    if not EK_B:
        return None
    html_metni = ("<html><head><meta charset='utf-8'><style>" + CSS + "</style></head><body>"
                  + ek_b_html() + "</body></html>")
    return pdf_bas(html_metni, KOK / "00_Kapak" / "_ekb.pdf")


def ek_ekle(yol, ekb=None):
    """Raporun sonuna Ek A UML sayfasini ve varsa Ek B konsol sayfalarini ekler."""
    from pypdf import PdfReader, PdfWriter, PageObject, Transformation
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    import io
    okuyucu = PdfReader(str(yol))
    yazici = PdfWriter()
    for sayfa in okuyucu.pages:
        yazici.add_page(sayfa)
    uml = PdfReader(str(KOK / "UML" / "UML_Sinif_Diyagrami.pdf"))
    gen, yuk = 841.89, 595.28
    yeni = PageObject.create_blank_page(width=gen, height=yuk)
    yeni.merge_transformed_page(uml.pages[0], Transformation().scale(0.64).translate(40, 30))
    try:
        pdfmetrics.registerFont(TTFont("ArialTR", "C:/Windows/Fonts/arial.ttf"))
        font = "ArialTR"
    except Exception:
        font = "Helvetica"
    tampon = io.BytesIO()
    c = canvas.Canvas(tampon, pagesize=(gen, yuk))
    c.setFont(font, 11.5)
    c.setFillColorRGB(0.55, 0.10, 0.10)
    c.drawString(40, 572, "Ek A. UML Sınıf Diyagramı")
    c.save()
    tampon.seek(0)
    yeni.merge_page(PdfReader(tampon).pages[0])
    yazici.add_page(yeni)
    if ekb is not None:
        ek_oku = PdfReader(str(ekb))
        for ek_sayfa in ek_oku.pages:
            yazici.add_page(ek_sayfa)
    with open(yol, "wb") as f:
        yazici.write(f)


def kunye_temizle(yol):
    """PDF kunyesini bosaltir, uretim araci bilgisi dosyada kalmaz."""
    okuyucu = pypdf.PdfReader(yol)
    yazici = pypdf.PdfWriter()
    for sayfa in okuyucu.pages:
        yazici.add_page(sayfa)
    bilgi = yazici._info.get_object()
    for anahtar in list(bilgi.keys()):
        del bilgi[anahtar]
    gecici = str(yol) + ".tmp"
    with open(gecici, "wb") as dosya:
        yazici.write(dosya)
    os.replace(gecici, yol)


def uret():
    """Iki gecisle uretir: once yer tutucuyla basar, sayfa numaralarini bulur, sonra bastan basar."""
    temel = ("<html><head><meta charset='utf-8'><style>" + CSS + "</style></head><body>"
             + kapak() + govde() + "</body></html>")
    basliklar = baslik_listesi(temel.replace("<!--TOC-->", ""))

    bos = temel.replace("<!--TOC-->", icindekiler_html(basliklar, {}))
    ham = pdf_bas(bos, KOK / "00_Kapak/_rapor_ham1.pdf")
    sayfalar = sayfa_bul(ham, basliklar)

    icerik = temel.replace("<!--TOC-->", icindekiler_html(basliklar, sayfalar))
    ham = pdf_bas(icerik, KOK / "00_Kapak/_rapor_ham2.pdf")
    dogrulama = sayfa_bul(ham, basliklar)
    if dogrulama != sayfalar:
        sayfalar = dogrulama
        icerik = temel.replace("<!--TOC-->", icindekiler_html(basliklar, sayfalar))
        ham = pdf_bas(icerik, KOK / "00_Kapak/_rapor_ham3.pdf")
        dogrulama = sayfa_bul(ham, basliklar)
        if dogrulama != sayfalar:
            raise SystemExit("HATA: sayfa numaralari kararli degil, icindekiler kayiyor")

    ekb = ek_b_pdf()
    altbilgi_ekle(ham, CIKTI)
    ek_ekle(CIKTI, ekb)
    if ekb is not None:
        ekb.unlink(missing_ok=True)
    kunye_temizle(CIKTI)
    for eski in (KOK / "00_Kapak").glob("_rapor_ham*.pdf"):
        eski.unlink(missing_ok=True)
    print("uretildi:", CIKTI, os.path.getsize(CIKTI), "bayt |", len(dogrulama), "baslik")


def altbilgi_ekle(kaynak, hedef):
    """Her sayfaya altbilgi yazar. Kapak sayfasi atlanir."""
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.lib.pagesizes import A4
    import io
    try:
        pdfmetrics.registerFont(TTFont("ArialTR", "C:/Windows/Fonts/arial.ttf"))
        font = "ArialTR"
    except Exception:
        font = "Helvetica"

    okuyucu = PdfReader(str(kaynak))
    toplam = len(okuyucu.pages)
    yazici = PdfWriter()
    sol = "BLG205 Nesne Tabanlı Programlamaya Giriş"
    orta = "Kişisel Gelir Gider ve Bütçe Takip Sistemi"
    for i, sayfa in enumerate(okuyucu.pages):
        if i > 0:
            tampon = io.BytesIO()
            c = canvas.Canvas(tampon, pagesize=A4)
            c.setFont(font, 7.5)
            c.setStrokeColorRGB(0.7, 0.7, 0.7)
            c.line(51, 40, A4[0] - 51, 40)
            c.setFillColorRGB(0.35, 0.35, 0.35)
            c.drawString(51, 29, f"{sol}  |  {orta}")
            c.drawRightString(A4[0] - 51, 29, f"Cengiz Kılıç 251205027  ·  Sayfa {i} / {toplam - 1}")
            c.save()
            tampon.seek(0)
            sayfa.merge_page(PdfReader(tampon).pages[0])
        yazici.add_page(sayfa)
    with open(hedef, "wb") as f:
        yazici.write(f)


if __name__ == "__main__":
    uret()
