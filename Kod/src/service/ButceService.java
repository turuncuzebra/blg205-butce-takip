package service;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.YearMonth;
import java.time.format.DateTimeFormatter;
import java.time.format.ResolverStyle;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Locale;
import java.util.stream.Collectors;
import exception.GecersizTutarException;
import exception.KayitBulunamadiException;
import model.ButceHesabi;
import model.Gelir;
import model.Gider;
import model.Islem;
import model.Kategori;
import model.Raporlanabilir;
import model.SabitGider;

/** ButceService: hesaplama, listeler, raporlar ve dosya islemleri. */
public class ButceService {
    private static final String DOSYA = "data/islemler.txt";
    private static final DateTimeFormatter AY_BICIM =
            DateTimeFormatter.ofPattern("MM.uuuu").withResolverStyle(ResolverStyle.STRICT);
    private static final YearMonth VARSAYILAN_AY = YearMonth.of(2026, 11);
    private ButceHesabi hesap;
    private ArrayList<Islem> islemler = new ArrayList<>();
    private HashMap<String, Kategori> kategoriler = new HashMap<>();
    private int atlananSatir = 0;

    /** Servisi verilen hesap bilgisiyle olusturur. */
    public ButceService(ButceHesabi hesap) { this.hesap = hesap; }

    /** Kayit listesini degistirilemez gorunum olarak dondurur. */
    public List<Islem> getIslemler() { return Collections.unmodifiableList(islemler); }

    /** Hic kategori yuklu degilse true doner. */
    public boolean kategoriYokMu() { return kategoriler.isEmpty(); }

    /** Okunamayan dosya satiri sayisini dondurur. */
    public int getAtlananSatir() { return atlananSatir; }

    /** Kategori adini arama anahtarina cevirir: bosluklari atar, Turkce I harflerini i yapar. */
    private String anahtar(String ad) {
        return ad.trim().replace('\u0130', 'i').replace('\u0131', 'i').toLowerCase(Locale.ROOT);
    }

    /** Kategoriyi anahtariyla sozluge ekler. */
    public void kategoriEkle(Kategori k) {
        kategoriler.put(anahtar(k.getAd()), k);
    }

    /** Verilen adda kategori varsa dondurur, yoksa null dondurur. */
    public Kategori kategoriBul(String ad) {
        if (ad == null) return null;
        return kategoriler.get(anahtar(ad));
    }

    /** Kaydi turu ile kategorisinin uyumunu kontrol ederek listeye ekler. */
    public void islemEkle(Islem i) {
        String beklenenTip = i instanceof Gelir ? "GELIR" : "GIDER";
        if (!i.getKategori().getTip().equals(beklenenTip)) {
            throw new IllegalArgumentException("kategori turu islem turune uygun degil.");
        }
        i.getId();
        islemler.add(i);
    }

    /** Numarasi verilen kaydi siler, bulamazsa KayitBulunamadiException firlatir. */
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

    /** Butun kayitlari ekrana yazar. */
    public void tumIslemleriListele() {
        System.out.println("------- KAYITLI ISLEMLER -------");
        islemler.forEach(System.out::println);
        System.out.println("Toplam kayit: " + islemler.size());
    }

    /** Kategorileri ekrana yazar. */
    public void kategorileriListele() {
        System.out.println("Kategoriler:");
        kategoriler.values().forEach(System.out::println);
    }

    /** Arti etkili kayitlarin toplamini dondurur. */
    public double toplamGelir() {
        return islemler.stream().filter(i -> i.butceEtkisi() > 0)
                .mapToDouble(Islem::butceEtkisi).sum();
    }

    /** Eksi etkili kayitlarin toplamini duz sayi olarak dondurur. */
    public double toplamGider() {
        return islemler.stream().filter(i -> i.butceEtkisi() < 0)
                .mapToDouble(i -> -i.butceEtkisi()).sum();
    }

    /** Baslangic bakiye ile gelir ve gideri birlestirip net bakiyeyi dondurur. */
    public double netBakiye() {
        return hesap.getBaslangicBakiye() + toplamGelir() - toplamGider();
    }

    /** Kayitlardaki en son ayi MM.yyyy biciminde dondurur. */
    public String sonAy() {
        YearMonth enSon = islemler.stream()
                .map(i -> i.ayDegeri())
                .max(Comparator.naturalOrder())
                .orElse(VARSAYILAN_AY);
        return enSon.format(AY_BICIM);
    }

    /** Ay metnini YearMonth'a cevirir, gecersizse IllegalArgumentException firlatir. */
    private YearMonth ayCoz(String ay) {
        try {
            return YearMonth.parse(ay.trim(), AY_BICIM);
        } catch (Exception e) {
            throw new IllegalArgumentException("ay MM.yyyy biciminde olmali.");
        }
    }

    /** Verilen ayin gider toplamini dondurur. */
    public double aylikGider(String ay) {
        YearMonth ayDegeri = ayCoz(ay);
        return islemler.stream()
                .filter(i -> i.ayDegeri().equals(ayDegeri) && i.butceEtkisi() < 0)
                .mapToDouble(i -> -i.butceEtkisi()).sum();
    }

    /** Butce ozetini ekrana yazar. */
    public void butceOzeti() {
        String ay = sonAy();
        double buAyGider = aylikGider(ay);
        String limitDurumu = hesap.limitAsildiMi(buAyGider) ? "Sinir asildi" : "Sinir asilmadi";
        double net = netBakiye();
        String netMetni = (net < 0 ? "-" : "") + Islem.paraYaz(net);
        System.out.println("---- BUTCE OZETI ----");
        System.out.println("Hesap        : " + hesap);
        System.out.println("Baslangic    : " + Islem.paraYaz(hesap.getBaslangicBakiye()) + " TL");
        System.out.println("Toplam gelir : " + Islem.paraYaz(toplamGelir()) + " TL");
        System.out.println("Toplam gider : " + Islem.paraYaz(toplamGider()) + " TL");
        System.out.println("Net bakiye   : " + netMetni + " TL");
        System.out.println("Son ay (" + ay + ") gider: " + Islem.paraYaz(buAyGider)
                + " TL, limit: " + Islem.paraYaz(hesap.getAylikLimit()) + " TL");
        System.out.println("Limit durumu : " + limitDurumu);
    }

    /** Islem turlerinin sayisini ekrana yazar. */
    public void tipAnalizi() {
        long gelir = islemler.stream().filter(i -> i instanceof Gelir).count();
        long sabit = islemler.stream().filter(i -> i instanceof SabitGider).count();
        long gider = islemler.stream().filter(i -> i instanceof Gider && !(i instanceof SabitGider)).count();
        System.out.println("Gelir: " + gelir + " | Gider: " + gider
                + " | Sabit gider: " + sabit + " | Toplam: " + islemler.size());
    }

    /** Kayitlari tarihe veya tutara gore sirali yeni bir listeye kopyalar. */
    public ArrayList<Islem> sirala(boolean tutaraGore) {
        if (tutaraGore) {
            return islemler.stream().sorted(Comparator.comparingDouble(Islem::getTutar).reversed())
                    .collect(Collectors.toCollection(ArrayList::new));
        }
        return islemler.stream().sorted().collect(Collectors.toCollection(ArrayList::new));
    }

    /** Kategori adina gore toplam tutarlari dondurur. */
    public HashMap<String, Double> kategoriOzeti() {
        return islemler.stream().collect(Collectors.groupingBy(
                i -> i.getKategori().getAd(), HashMap::new, Collectors.summingDouble(Islem::getTutar)));
    }

    /** Verilen ayin kayitlarini tarih sirali rapor satirlari olarak dondurur. */
    public ArrayList<String> aylikRapor(String ay) {
        YearMonth ayDegeri = ayCoz(ay);
        return islemler.stream().filter(i -> i.ayDegeri().equals(ayDegeri)).sorted()
                .map(Raporlanabilir::raporSatiri).collect(Collectors.toCollection(ArrayList::new));
    }

    /** Dosyadaki kategorileri ve islemleri okur, dosya yoksa false dondurur. */
    public boolean yukle() {
        atlananSatir = 0;
        if (!Files.exists(Path.of(DOSYA))) return false;
        try {
            ArrayList<String> satirlar = new ArrayList<>(Files.readAllLines(Path.of(DOSYA)));
            if (!satirlar.isEmpty() && satirlar.get(0).startsWith("\uFEFF")) {
                satirlar.set(0, satirlar.get(0).substring(1));
            }
            for (String satir : satirlar) {
                if (satir.isBlank()) continue;
                try {
                    String[] parca = satir.split("\\|", -1);
                    if (parca[0].equals("K")) {
                        kategoriEkle(new Kategori(parca[1], parca[2]));
                    } else if (!parca[0].equals("I")) {
                        atlananSatir++;
                    }
                } catch (Exception bozukSatir) {
                    atlananSatir++;
                }
            }
            for (String satir : satirlar) {
                if (satir.isBlank()) continue;
                try {
                    String[] parca = satir.split("\\|", -1);
                    if (parca[0].equals("I")) islemSatiriOlustur(parca);
                } catch (Exception bozukSatir) {
                    atlananSatir++;
                }
            }
        } catch (IOException e) {
            System.out.println("Uyari: dosya okunamadi.");
        }
        return true;
    }

    /** I satirindan kaydin numarasini, turunu ve alanlarini okuyup nesneyi olusturur. */
    private void islemSatiriOlustur(String[] parca) throws GecersizTutarException {
        int id = Integer.parseInt(parca[1]);
        if (id <= 0 || islemler.stream().anyMatch(mevcut -> mevcut.getId() == id)) {
            throw new IllegalArgumentException("gecersiz kayit numarasi.");
        }
        String tur = parca[2];
        Kategori kategori = kategoriBul(parca[6]);
        if (kategori == null) {
            throw new IllegalArgumentException("kategori bulunamadi.");
        }
        double tutar = Double.parseDouble(parca[4]);
        Islem islem;
        if (tur.equals("Gelir")) {
            islem = new Gelir(parca[3], tutar, parca[5], kategori, parca[7], id);
        } else if (tur.equals("Sabit Gider")) {
            int gun = Integer.parseInt(parca[8]);
            islem = new SabitGider(parca[3], tutar, parca[5], kategori, parca[7], gun, id);
        } else if (tur.equals("Gider")) {
            islem = new Gider(parca[3], tutar, parca[5], kategori, parca[7], id);
        } else {
            throw new IllegalArgumentException("bilinmeyen tur.");
        }
        islemEkle(islem);
    }

    /** Kategorileri ve islemleri dosyaya yazar, basariliysa true dondurur. */
    public boolean kaydet() {
        ArrayList<String> satirlar = new ArrayList<>();
        for (Kategori k : kategoriler.values()) {
            satirlar.add("K|" + k.getAd() + "|" + k.getTip());
        }
        for (Islem i : islemler) {
            satirlar.add(i.dosyaSatiri());
        }
        try {
            Files.createDirectories(Path.of("data"));
            Files.write(Path.of(DOSYA), satirlar);
            return true;
        } catch (IOException e) {
            System.out.println("Uyari: dosyaya yazilamadi.");
            return false;
        }
    }
}
