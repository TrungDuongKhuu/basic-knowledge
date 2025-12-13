public class Ex1 {
    public static void main (String[] agrs){
        System.out.println(factorial(4));
        System.out.println(xPow(2,3));
        System.out.println(countDigits(21456));
        System.out.println(checkPrime(999));
        System.out.println(findGCD(36,60));
    }

    public static int factorial(int n) {
        int result = 1;
        for (int i = 1; i <= n; i++){
            result *= i;
        }
        return result;
    }

    public static int xPow (int x ,int n){
        int result = 1;
        for (int i = 1; i <= n; i++){
            result *= x;
        }
        return result;
    }

    public static int countDigits (int n){
        int count = 0;
        while(n > 0){
            count++;
            n = n/10;
        }
        return count;
    }

    public static boolean checkPrime (int n){
        for (int i = 2; i < n; i++){
            if(n%i == 0){
                return false;
            }
        }
        return true;
    }

    public static int findGCD (int n, int m){
        while(n != m){
            if(n > m){
                n = n - m;
            }
            else {
                m = m - n;
            }
        }
        return n;
    }
}