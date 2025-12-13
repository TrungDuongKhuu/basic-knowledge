public class Cau2{
    public static void main (String[] agrs){
        int result1 = recur(2, 3); // 2^3 = 8
        System.out.println("Result 1: " + result1);

        int result2 = recur(5, 2); // 5^2 = 25
        System.out.println("Result 2: " + result2);

        int result3 = recur(3, 0); // 3^0 = 1
        System.out.println("Result 3: " + result3);

        int result4 = recur(10, 1); // 10^1 = 10
        System.out.println("Result 4: " + result4);
    }

    public static int recur(int n, int k){
        if(k == 0) return 1;
        return n * recur(n, k-1);
    }
}