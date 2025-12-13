public class Ex3 {
    public static void main (String[] agrs){
        System.out.println(checkPrime(2,2));
        }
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
