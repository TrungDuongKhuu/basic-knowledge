public class Ex4 {
    public static void main (String[] agrs){
        System.out.println(calculateA(5));
        System.out.println(calculateB(5));
        System.out.println(calculateC(4));
        System.out.println(calculateD(4,3));
        System.out.println(calculateE(4));
    }

    public static int calculateA(int n){
        if(n == 1)
            return 3;
        return (2*n+1) + calculateA(n-1);
    }

    public static int factorial(int n){
        if(n == 0 || n == 1){
            return 1;
        }
        return n * factorial(n-1);
    }

    public static int calculateB(int n){
        if(n == 1|| n == 0) 
            return 1;
        return factorial(n) + calculateB(n- 1);
    }

    public static int calculateC(int n){
        if(n == 1|| n == 0) 
            return 1;
        return factorial(n) * calculateC (n-1);
    }

    public static int calculateD (int n, int r){
        if(r == 0)
            return 1;
        if (n == r)
            return factorial(n);
        return n * calculateD(n-1, r-1);
    }
    public static double calculateE(int n){
        if (n == 1)
            return 3;
        return Math.pow(2, n) + Math.pow(n, 2) + calculateE(n-1);
    }
}
