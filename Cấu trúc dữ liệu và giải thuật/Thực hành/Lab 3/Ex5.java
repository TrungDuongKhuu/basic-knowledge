public class Ex5 {
    public static void main (String[] agrs){
        System.out.println(convertBinary(8));
        System.out.println(convertBinary(10));
        System.out.println(convertBinary(20));

    }

    public static int convertBinary(int n){
        if(n == 0)
            return 0;
        return n % 2 + 10 * convertBinary(n/2);
    }
}
