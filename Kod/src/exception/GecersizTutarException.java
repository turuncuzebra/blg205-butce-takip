package exception;

/** GecersizTutarException: tutar sifir, eksi veya sonsuz oldugunda firlatilir. */
public class GecersizTutarException extends Exception {
    private static final long serialVersionUID = 1L;

    /** Istisnayi kullaniciya gosterilecek mesajla olusturur. */
    public GecersizTutarException(String mesaj) {
        super(mesaj);
    }
}
