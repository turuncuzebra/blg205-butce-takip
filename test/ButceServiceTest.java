package test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;

import org.junit.jupiter.api.Test;

import exception.GecersizTutarException;
import exception.KayitBulunamadiException;
import model.ButceHesabi;
import model.Gelir;
import model.Gider;
import model.Islem;
import model.Kategori;
import model.SabitGider;
import service.ButceService;

/** ButceServiceTest: model ve servis kurallarini JUnit ile dogrular. */
class ButceServiceTest {

    private Kategori maas() {
        return new Kategori("Maas", "GELIR");
    }

    private Kategori kira() {
        return new Kategori("Kira", "GIDER");
    }

    private ButceService ornekServis() throws GecersizTutarException {
        ButceService servis = new ButceService(new ButceHesabi("Test", "1", 5000.0, 25000.0));
        Kategori maas = maas();
        Kategori kira = kira();
        servis.kategoriEkle(maas);
        servis.kategoriEkle(kira);
        servis.islemEkle(new Gelir("Proje geliri", 32000, "01.11.2026", maas, "Serbest"));
        servis.islemEkle(new Gelir("Burs", 6000, "05.11.2026", maas, "Burs"));
        servis.islemEkle(new SabitGider("Ev kirasi", 12500, "05.11.2026", kira, "Havale", 5));
        servis.islemEkle(new Gider("Market", 2450, "12.11.2026", kira, "Nakit"));
        return servis;
    }

    @Test
    void setTutarGecersizDegerleriReddeder() {
        Kategori k = maas();
        assertThrows(GecersizTutarException.class, () -> new Gelir("A", 0, "01.11.2026", k, "X"));
        assertThrows(GecersizTutarException.class, () -> new Gelir("A", -5, "01.11.2026", k, "X"));
        assertThrows(GecersizTutarException.class,
                () -> new Gelir("A", Double.POSITIVE_INFINITY, "01.11.2026", k, "X"));
        assertThrows(GecersizTutarException.class, () -> new Gelir("A", Double.NaN, "01.11.2026", k, "X"));
    }

    @Test
    void setTarihTakvimdeOlmayanTarihiReddeder() throws GecersizTutarException {
        Kategori k = maas();
        IllegalArgumentException hata = assertThrows(IllegalArgumentException.class,
                () -> new Gelir("A", 100, "31.02.2026", k, "X"));
        assertEquals("tarih gg.aa.yyyy biciminde olmali.", hata.getMessage());
        Gelir g = new Gelir("A", 100, "29.02.2024", k, "X");
        assertEquals("29.02.2024", g.getTarih());
    }

    @Test
    void kategoriTuruYalnizcaGelirVeyaGiderOlabilir() {
        assertEquals("GELIR", new Kategori("Maas", "gelir").getTip());
        assertEquals("GIDER", new Kategori("Kira", " GIDER ").getTip());
        assertThrows(IllegalArgumentException.class, () -> new Kategori("X", "DIGER"));
        assertThrows(IllegalArgumentException.class, () -> new Kategori("", "GELIR"));
    }

    @Test
    void gelirVeGiderButceyeFarkliEtkiEder() throws GecersizTutarException {
        Gelir g = new Gelir("A", 100, "01.11.2026", maas(), "X");
        Gider d = new Gider("B", 40, "01.11.2026", kira(), "Nakit");
        assertEquals(100.0, g.butceEtkisi());
        assertEquals(-40.0, d.butceEtkisi());
        assertTrue(g.compareTo(d) > 0 || g.compareTo(d) < 0);
    }

    @Test
    void sabitGiderGunuTarihtenAlir() throws GecersizTutarException {
        SabitGider s = new SabitGider("Su faturasi", 1500, "20.11.2026", kira(), "Havale");
        assertEquals(20, s.getGun());
        assertEquals("Sabit Gider", s.tip());
    }

    @Test
    void sabitGiderGunUyumsuzlugunuReddeder() {
        assertThrows(IllegalArgumentException.class,
                () -> new SabitGider("Su faturasi", 1500, "20.11.2026", kira(), "Havale", 5));
        assertThrows(IllegalArgumentException.class,
                () -> new SabitGider("Su faturasi", 1500, "20.11.2026", kira(), "Havale", 32));
    }

    @Test
    void islemEkleKategoriTurunuDenetler() throws GecersizTutarException {
        ButceService servis = new ButceService(new ButceHesabi("Test", "1", 0, 100));
        Kategori kira = kira();
        servis.kategoriEkle(kira);
        Gelir yanlis = new Gelir("Yanlis", 100, "01.11.2026", kira, "X");
        IllegalArgumentException hata = assertThrows(IllegalArgumentException.class,
                () -> servis.islemEkle(yanlis));
        assertEquals("kategori turu islem turune uygun degil.", hata.getMessage());
        assertTrue(servis.getIslemler().isEmpty());
    }

    @Test
    void islemSilKaydiSilerVeOlmayaniReddeder() throws Exception {
        ButceService servis = ornekServis();
        int adet = servis.getIslemler().size();
        int id = servis.getIslemler().get(0).getId();
        servis.islemSil(id);
        assertEquals(adet - 1, servis.getIslemler().size());
        assertThrows(KayitBulunamadiException.class, () -> servis.islemSil(99999));
    }

    @Test
    void toplamlarVeNetBakiyeDogrudur() throws GecersizTutarException {
        ButceService servis = ornekServis();
        assertEquals(38000.0, servis.toplamGelir());
        assertEquals(14950.0, servis.toplamGider());
        assertEquals(28050.0, servis.netBakiye());
        assertFalse(servis.kategoriYokMu());
    }

    @Test
    void sonAyEnBuyukAyiBulur() throws GecersizTutarException {
        ButceService servis = ornekServis();
        assertEquals("11.2026", servis.sonAy());
        servis.islemEkle(new Gelir("Ocak", 100, "03.01.2027", maas(), "X"));
        assertEquals("01.2027", servis.sonAy());
        ButceService bos = new ButceService(new ButceHesabi("Test", "1", 0, 100));
        assertEquals("11.2026", bos.sonAy());
    }

    @Test
    void aylikRaporAyiDogrularVeDogruKayitlariDondurur() throws GecersizTutarException {
        ButceService servis = ornekServis();
        IllegalArgumentException hata = assertThrows(IllegalArgumentException.class,
                () -> servis.aylikRapor("13.2026"));
        assertEquals("ay MM.yyyy biciminde olmali.", hata.getMessage());
        ArrayList<String> satirlar = servis.aylikRapor("11.2026");
        assertEquals(4, satirlar.size());
        assertTrue(satirlar.get(0).startsWith("01.11.2026"));
        assertTrue(servis.aylikRapor("12.2026").isEmpty());
    }

    @Test
    void kategoriOzetiToplamlariGruplar() throws GecersizTutarException {
        ButceService servis = ornekServis();
        HashMap<String, Double> ozet = servis.kategoriOzeti();
        assertEquals(38000.0, ozet.get("Maas"));
        assertEquals(14950.0, ozet.get("Kira"));
    }

    @Test
    void kayitNumarasiDosyayaYazilirVeKorunur() throws GecersizTutarException {
        Gelir yuklenen = new Gelir("Eski kayit", 100, "01.11.2026", maas(), "X", 500);
        assertEquals(500, yuklenen.getId());
        assertTrue(yuklenen.dosyaSatiri().startsWith("I|500|Gelir|Eski kayit|"));
        Gelir yeni = new Gelir("Yeni kayit", 100, "01.11.2026", maas(), "X");
        assertTrue(yeni.getId() > 500);
    }

    @Test
    void dosyaSatiriDikeyCizgiyiTemizlerVeSabitGiderGunuYazar() throws GecersizTutarException {
        Gelir g = new Gelir("A|B", 100, "01.11.2026", maas(), "K|X");
        assertEquals("I|" + g.getId() + "|Gelir|A B|100.0|01.11.2026|Maas|K X", g.dosyaSatiri());
        SabitGider s = new SabitGider("Kira", 12500, "05.11.2026", kira(), "Havale", 5);
        assertTrue(s.dosyaSatiri().endsWith("|Kira|Havale|5"));
    }

    @Test
    void paraYazIkiBasamakliVeIsaretsizYazar() {
        assertEquals("5000.00", Islem.paraYaz(-5000));
        assertEquals("1500.50", Islem.paraYaz(1500.5));
    }

    @Test
    void getIslemlerDegistirilemezListeDondurur() throws GecersizTutarException {
        ButceService servis = ornekServis();
        List<Islem> liste = servis.getIslemler();
        assertEquals(4, liste.size());
        assertThrows(UnsupportedOperationException.class,
                () -> liste.add(new Gelir("Yeni", 100, "01.11.2026", maas(), "X")));
        assertThrows(UnsupportedOperationException.class, () -> liste.remove(0));
        assertEquals(4, servis.getIslemler().size());
    }

    @Test
    void kaydedilenKayitlarYenidenYuklenir() throws Exception {
        veriDosyasiKorunarak(() -> {
            Files.deleteIfExists(Path.of("data/islemler.txt"));
            ButceService yazan = new ButceService(new ButceHesabi("Test", "1", 5000, 25000));
            yazan.kategoriEkle(maas());
            yazan.kategoriEkle(kira());
            yazan.islemEkle(new Gelir("Proje", 1000, "01.11.2026", maas(), "Serbest"));
            yazan.islemEkle(new SabitGider("Kira", 500, "05.11.2026", kira(), "Havale", 5));
            assertTrue(yazan.kaydet());
            ButceService okuyan = new ButceService(new ButceHesabi("Test", "1", 5000, 25000));
            assertTrue(okuyan.yukle());
            assertEquals(0, okuyan.getAtlananSatir());
            assertEquals(2, okuyan.getIslemler().size());
            assertEquals(1000.0, okuyan.toplamGelir());
            assertEquals(500.0, okuyan.toplamGider());
            assertEquals(5500.0, okuyan.netBakiye());
            assertEquals("Sabit Gider", okuyan.getIslemler().get(1).tip());
            assertTrue(okuyan.getIslemler().get(0).dosyaSatiri().endsWith("|Serbest"));
        });
    }

    @Test
    void dosyadanYuklenenNumaraKorunur() throws Exception {
        veriDosyasiKorunarak(() -> {
            Files.deleteIfExists(Path.of("data/islemler.txt"));
            ButceService yazan = new ButceService(new ButceHesabi("Test", "1", 0, 100));
            yazan.kategoriEkle(maas());
            yazan.islemEkle(new Gelir("Eski kayit", 100, "01.11.2026", maas(), "X", 700));
            assertTrue(yazan.kaydet());
            ButceService okuyan = new ButceService(new ButceHesabi("Test", "1", 0, 100));
            assertTrue(okuyan.yukle());
            assertEquals(700, okuyan.getIslemler().get(0).getId());
            okuyan.islemEkle(new Gelir("Yeni kayit", 50, "02.11.2026", maas(), "X"));
            assertTrue(okuyan.getIslemler().get(1).getId() > 700);
        });
    }

    @Test
    void bozukSatirDigerKayitlariEngellemez() throws Exception {
        veriDosyasiKorunarak(() -> {
            Files.createDirectories(Path.of("data"));
            Files.writeString(Path.of("data/islemler.txt"),
                    "K|Maas|GELIR\nK|Kira|GIDER\n"
                    + "I|500|Gelir|Gecerli gelir|100.0|01.11.2026|Maas|X\n"
                    + "X|bozuk satir\n"
                    + "I|abc|Gelir|Bozuk numara|100.0|01.11.2026|Maas|X\n"
                    + "I|501|Gider|Gecerli gider|50.0|02.11.2026|Kira|Nakit\n");
            ButceService servis = new ButceService(new ButceHesabi("Test", "1", 0, 100));
            assertTrue(servis.yukle());
            assertEquals(2, servis.getAtlananSatir());
            assertEquals(2, servis.getIslemler().size());
            assertEquals(500, servis.getIslemler().get(0).getId());
            assertEquals(501, servis.getIslemler().get(1).getId());
            assertEquals(100.0, servis.toplamGelir());
            assertEquals(50.0, servis.toplamGider());
        });
    }

    private void veriDosyasiKorunarak(DosyaTesti testi) throws Exception {
        Path dosya = Path.of("data/islemler.txt");
        byte[] yedek = Files.exists(dosya) ? Files.readAllBytes(dosya) : null;
        try {
            testi.calistir();
        } finally {
            if (yedek == null) {
                Files.deleteIfExists(dosya);
            } else {
                Files.createDirectories(dosya.getParent());
                Files.write(dosya, yedek);
            }
        }
    }

    private interface DosyaTesti {
        void calistir() throws Exception;
    }
}
