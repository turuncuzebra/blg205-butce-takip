package exception;

/** KayitBulunamadiException: silinecek numara listede yoksa firlatilir. */
public class KayitBulunamadiException extends Exception {
    private static final long serialVersionUID = 1L;

    /** Istisnayi kullaniciya gosterilecek mesajla olusturur. */
    public KayitBulunamadiException(String mesaj) {
        super(mesaj);
    }
}
