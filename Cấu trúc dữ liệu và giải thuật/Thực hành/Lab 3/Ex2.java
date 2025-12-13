public class Ex2 {
    public static void main (String[] agrs){
        
    System.out.println(factorial(4));
    System.out.println(xPow(2,4));
    System.out.println(countDigits(214567));
    System.out.println(checkPrime(4,2));
    System.out.println(findGCD(63,42));
    }

    public static int factorial(int n){
        if(n == 0 || n == 1){
            return 1;
        }
        return n * factorial(n-1);
    }

    public static int xPow(int x, int n){
        if(n == 0) return 1;
        if(n == 1) return x;
        return x * xPow(x, n-1);
    }

    public static int countDigits(int n){
        if(n / 10 == 0){
            return 1;
        }
        return 1 + countDigits(n/10);
    }

    public static int findGCD(int n, int m){
        if(n == 0 || m == 0) return 0;
        if(n == m) return n;
        if (n > m ) return findGCD(n-m, m);
        else return findGCD(n, m-n);
    }

    // Ex 3: 
    public static boolean checkPrime(int n, int d){
        if(n <= 2 ) 
            return (n==2) ? true : false;
        if(n % d == 0)  
            return false;
        if (d * d > n) 
            return true;
        return checkPrime(n, d+1);
    }
}