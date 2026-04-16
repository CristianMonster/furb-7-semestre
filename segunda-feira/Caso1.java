import javax.crypto.Cipher;
import javax.crypto.spec.SecretKeySpec;

public class Caso1 {
    public static void main(String[] args) throws Exception {
        byte[] chave = {65, 66, 67, 68, 69};
        SecretKeySpec secretKey = new SecretKeySpec(chave, "Blowfish");

        Cipher cipher = Cipher.getInstance("Blowfish/ECB/PKCS5Padding");
        cipher.init(Cipher.ENCRYPT_MODE, secretKey);

        byte[] cifrado = cipher.doFinal("FURB".getBytes());

        System.out.println("Texto simples: FURB");
        System.out.println("\nTexto cifrado (hex):");
        for (int i = 0; i < cifrado.length; i++) {
            System.out.printf("%02X", cifrado[i] & 0xFF);
            if ((i + 1) % 8 == 0) {
                System.out.println();
            } else {
                System.out.print(" ");
            }
        }
        System.out.println("\nTamanho: " + cifrado.length + " bytes");
    }
}
