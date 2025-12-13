public class Recursive { 
    public static void main (String[] arg){
        int n = 3;
        int result = recursion(n);
        System.out.println("Recursive Result: " + result);
    }

    public static int recursion(int n){
        if(n == 1){
            return 3;
        } else {
            return pow(2,n) + pow(n,2) + recursion(n-1);
        }
    }

    public static int pow(int x, int n){
        if(n == 1){
            return x;
        }else {
            return x * pow(x, n-1);
        }
    }
}