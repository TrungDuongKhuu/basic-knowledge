public class Reverse {
    public static void main(String[] args) {
        if (args.length != 1) {
            System.err.println("Usage: java Reverse <string>");
            return;
        }

        String input = args[0];
        String reversed = new StringBuilder(input).reverse().toString();

        System.out.println(reversed);
    }
}
