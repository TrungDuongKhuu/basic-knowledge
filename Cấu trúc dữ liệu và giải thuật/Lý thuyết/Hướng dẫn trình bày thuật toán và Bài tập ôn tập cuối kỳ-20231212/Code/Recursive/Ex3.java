public class Ex3 {
    public static void main(String[] args) {
        System.out.println(recursionA(3));
        System.out.println(iterationA(3));
        System.out.println(recursionB(300));
        System.out.println(iterationB(300));
        System.out.println(recursionC(5,3));
        System.out.println(iterationC(5,3));
        System.out.println(recursionD(10));
        System.out.println(iterationD(10));
    }

    public static double recursionA(int n){
        if(n == 0){
            return 2;
        }
        return 2.0 - 1.0 / 2.0 * recursionA(n-1);
    }

    public static double iterationA(int n){
        double result = 2;
        for(int i = n; i > 0; i--){
                result = 2.0 - 1.0 / 2.0 * result;
        }
        return result ;
    }

    public static double recursionB(int n){
        if(n < 10){
            return 1;
        }
        return 1 + recursionB(n/10);
    }

    public static double iterationB(int n){
        double result = 1;
        while(n >= 10){
            result = 1  + result;
            n = n/10;
        }
        return result;
    }

    public static double recursionC(int n, int k){
        if(k == 1){
            return n;
        }
        return n + recursionC(n,k-1);
    }

    public static double iterationC(int n,int k){
        double result = n;
        while(k > 1){
            result = n  + result;
            k--;
        }
        return result;
    }

    public static double recursionD(int n){
        if(n==0) return 0;
        if(n==1) return 1;
        return recursionD(n-1) + recursionD(n-2);
    }

    public static double iterationD(int n){
        if(n == 0) return 0;
        if(n == 1) return 1;

        double[] arr = new double[n+1];
        arr[0] = 0;
        arr[1] = 1;

        for (int i = 2; i <= n; i++){
            arr[i] = arr[i-1] + arr[i-2];
        }
        return arr[n];
    }
}
