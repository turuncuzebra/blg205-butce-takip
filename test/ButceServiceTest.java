package test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.HashMap;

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
}
