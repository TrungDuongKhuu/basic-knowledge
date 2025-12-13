public class Ex2 {
    public static void main(String[] args) {
        System.out.println(recursionA(3));
        System.out.println(iterationA(3));
        System.out.println(recursionB(3));
        System.out.println(iterationB(3));
        System.out.println(recursionC(3));
        System.out.println(iterationC(3));
        System.out.println(recursionD(3));
        System.out.println(iterationD(3));
        System.out.println(recursionE(3));
        System.out.println(iterationE(3));
    }

    public static int recursionA(int n){
        if(n == 1){
            return 2;
        }
        return(int) Math.pow(2,n) + recursionA(n-1);
    }

    public static int iterationA(int n){
        int result = 0;
        for (int i = 1; i <= n; i++){
            result += (int) Math.pow(2, i);
        }
        return result;
    }

    public static double recursionB(int n){
        if(n == 0){
            return 0.5;
        }
        return (n + 1.0)/2.0 + recursionB(n-1);
    }

    public static double iterationB(int n){
        double result = 0;
        for (int i = 0; i <= n; i++){
            result += (i+1.0)/2.0;
        }
        return result;
    }

    public static int factorial(int n){
        if(n==1 || n == 0) return 1;
        return n*factorial(n-1);
    }

    public static double recursionC(int n){
        if(n == 1){
            return 1;
        }
        return (double) (factorial(n)/(factorial(n-1)))  + recursionC(n-1);
    }

    public static double iterationC(int n){
        double result = 0;
        for (int i = 1; i <= n; i++){
            result += (double) (factorial(i)/factorial(i-1));
        }
        return result;
    }

    public static double recursionD(int n){
        if(n == 1){
            return 0;
        }
        return n*(n-1) + recursionD(n-1);
    }

    public static double iterationD(int n){
        double result = 0;
        for (int i = 1; i <= n; i++){
            result += i*(i-1);
        }
        return result;
    }

    public static double recursionE(int n){
        if(n == 1){
            return 1;
        }
        return n * recursionE(n-1);
    }

    public static double iterationE(int n){
        double result = 1;
        for (int i = 1; i <= n; i++){
            result *= i;
        }
        return result;
    }

}
