public class Sum {
    public static void main(String[] args) {
        if (args.length == 0) {
            System.err.println("Usage: java Sum <num1> <num2> ...");
            return;
        }

        int sum = 0;
        try {
            for (String arg : args) {
                sum += Integer.parseInt(arg);  // chuyển chuỗi thành số nguyên
            }
            System.out.println("Sum = " + sum);
        } catch (NumberFormatException e) {
            System.err.println("Error: All parameters must be integers.");
        }
    }
}
