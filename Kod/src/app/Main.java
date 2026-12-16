package app;

import java.io.Console;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Scanner;
import exception.GecersizTutarException;
import exception.KayitBulunamadiException;
import model.ButceHesabi;
import model.Gelir;
import model.Gider;
import model.Islem;
import model.Kategori;
import model.SabitGider;
import service.ButceService;

/** Main: menu, kullanici girdisi, hata mesajlari ve ornek veriler. */
public class Main {
    /** Yardimci metotlarla kullanilacak sinif uretilmez. */
    private Main() { }

    /** Programi baslatir, kayitlari yukler ve menu dongusunu calistirir. */
    public static void main(String[] args) {
        ButceHesabi hesap = new ButceHesabi("Cengiz Kilic", "251205027", 5000.0, 25000.0);
        ButceService servis = new ButceService(hesap);
        if (servis.yukle()) {
            System.out.println("Kayitlar dosyadan yuklendi: " + servis.getIslemler().size() + " kayit.");
            if (servis.getAtlananSatir() > 0) {
                System.out.println("Uyari: " + servis.getAtlananSatir() + " satir okunamadi, atlandi.");
            }
            if (servis.kategoriYokMu()) {
                ornekVerileriYukle(servis);
                System.out.println("Kategori bulunamadi, ornek veriler yuklendi.");
            }
        } else {
            ornekVerileriYukle(servis);
            System.out.println("Veri dosyasi bulunamadi, ornek veriler yuklendi.");
        }

        Console konsol = System.console();
        Scanner g = konsol != null
                ? new Scanner(System.in, konsol.charset())
                : new Scanner(System.in, StandardCharsets.UTF_8);
        while (true) {
            System.out.print("\n1) Listele 2) Ozet 3) Tur analizi 4) Gelir ekle 5) Gider ekle"
                    + " 6) Sil 7) Sirala 8) Raporlar 0) Cikis\nSeciminiz: ");
            if (!g.hasNextLine()) break;
            String secim = g.nextLine().trim();
            try {
                switch (secim) {
                    case "1" -> servis.tumIslemleriListele();
                    case "2" -> servis.butceOzeti();
                    case "3" -> servis.tipAnalizi();
                    case "4" -> ekle(servis, g, true);
                    case "5" -> ekle(servis, g, false);
                    case "6" -> sil(servis, g);
                    case "7" -> {
                        System.out.print("1) Tarih 2) Tutar: ");
                        String siralaSecim = satir(g);
                        if (siralaSecim.equals("1")) servis.sirala(false).forEach(System.out::println);
                        else if (siralaSecim.equals("2")) servis.sirala(true).forEach(System.out::println);
                        else System.out.println("Gecersiz secim.");
                    }
                    case "8" -> rapor(servis, g);
                    case "0" -> {
                        boolean kaydedildi = servis.kaydet();
                        System.out.println(kaydedildi ? "Kayitlar dosyaya kaydedildi. Program kapatiliyor."
                                : "Kayitlar dosyaya kaydedilemedi. Program kapatiliyor.");
                        return;
                    }
                    default -> System.out.println("Gecersiz secim. Menudeki bir numarayi girin.");
                }
            } catch (NumberFormatException e) {
                System.out.println("Hata: sayi girin.");
            } catch (KayitBulunamadiException e) {
                System.out.println("Hata: " + e.getMessage());
            } catch (IllegalArgumentException e) {
                System.out.println("Hata: " + e.getMessage());
            }
        }
        boolean kaydedildi = servis.kaydet();
        System.out.println("Giris akisi bitti, " + (kaydedildi ? "kayitlar kaydedildi."
                : "kayitlar kaydedilemedi.") + " Program kapatiliyor.");
    }

    /** Kullanici girdisini bosluklardan temizleyerek okur, girdi bittiyse bos metin dondurur. */
    private static String satir(Scanner g) {
        return g.hasNextLine() ? g.nextLine().trim() : "";
    }

    /** Numarasi girilen kaydi siler. */
    private static void sil(ButceService servis, Scanner g) throws KayitBulunamadiException {
        System.out.print("Silinecek numara: ");
        servis.islemSil(Integer.parseInt(satir(g)));
        System.out.println("Kayit silindi.");
    }

    /** Kategori ozeti veya aylik rapor menusunu calistirir. */
    private static void rapor(ButceService servis, Scanner g) {
        System.out.print("1) Kategori ozeti 2) Aylik rapor: ");
        String secim = satir(g);
        if (secim.equals("1")) {
            servis.kategoriOzeti().forEach((ad, toplam) ->
                    System.out.println(ad + ": " + Islem.paraYaz(toplam) + " TL"));
        } else if (secim.equals("2")) {
            System.out.print("Ay (MM.yyyy): ");
            ArrayList<String> satirlar = servis.aylikRapor(satir(g));
            if (satirlar.isEmpty()) System.out.println("Bu ayda kayit yok.");
            else satirlar.forEach(System.out::println);
        } else {
            System.out.println("Gecersiz secim.");
        }
    }

    /** Tutar metnini binlik ayiricidan bagimsiz olarak sayiya cevirir. */
    private static double tutarCoz(String metin) {
        String temiz = metin.trim().replace(" ", "");
        if (temiz.isEmpty()) {
            throw new NumberFormatException();
        }
        if (temiz.contains(",")) {
            temiz = temiz.replace(".", "").replace(",", ".");
        } else if (temiz.matches("[1-9]\\d{0,2}(\\.\\d{3})+")) {
            temiz = temiz.replace(".", "");
        }
        return Double.parseDouble(temiz);
    }

    /** Gelir veya gider ekleme adimlarini yurutur. */
    private static void ekle(ButceService servis, Scanner g, boolean gelirMi) {
        System.out.println(gelirMi ? "--- YENI GELIR ---" : "--- YENI GIDER ---");
        servis.kategorileriListele();
        System.out.print("Aciklama: ");
        String aciklama = satir(g);
        System.out.print("Tutar: ");
        String tutarMetni = satir(g);
        System.out.print("Tarih (gg.aa.yyyy): ");
        String tarih = satir(g);
        System.out.print("Kategori adi: ");
        Kategori kategori = servis.kategoriBul(satir(g));
        System.out.print(gelirMi ? "Kaynak: " : "Odeme yontemi: ");
        String ekBilgi = satir(g);
        boolean sabitMi = false;
        if (!gelirMi) {
            System.out.print("Sabit gider mi? (e/h): ");
            String cevap = satir(g);
            sabitMi = cevap.equalsIgnoreCase("e") || cevap.equalsIgnoreCase("evet");
        }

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
    }

    /** Dosya yoksa kullanilacak ornek kategorileri ve kayitlari yukler. */
    private static void ornekVerileriYukle(ButceService servis) {
        Kategori maas = new Kategori("Maas", "GELIR");
        Kategori burs = new Kategori("Burs", "GELIR");
        Kategori kira = new Kategori("Kira", "GIDER");
        Kategori fatura = new Kategori("Fatura", "GIDER");
        Kategori market = new Kategori("Market", "GIDER");
        for (Kategori k : new Kategori[] {maas, burs, kira, fatura, market}) {
            servis.kategoriEkle(k);
        }
        try {
            servis.islemEkle(new Gelir("Proje geliri", 32000, "01.11.2026", maas, "Serbest"));
            servis.islemEkle(new Gelir("Burs", 6000, "05.11.2026", burs, "Burs"));
            servis.islemEkle(new SabitGider("Ev kirasi", 12500, "05.11.2026", kira, "Havale", 5));
            servis.islemEkle(new SabitGider("Internet faturasi", 650, "10.11.2026", fatura, "Otomatik odeme", 10));
            servis.islemEkle(new Gider("Market alisverisi", 2450, "12.11.2026", market, "Kredi karti"));
            servis.islemEkle(new Gider("Java kitabi", 580, "14.11.2026", market, "Nakit"));
        } catch (GecersizTutarException e) {
            System.out.println("Ornek veri hatasi: " + e.getMessage());
        }
    }
}
