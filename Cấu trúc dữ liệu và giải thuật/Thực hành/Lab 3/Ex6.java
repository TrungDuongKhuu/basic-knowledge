public class Ex6 {
    public static void main (String[] agrs){
        int[] a = {1,2,3,4,5,-1,6};
        System.out.println(findMin(a.length-1, a));
        System.out.println(findSum(a.length-1, a));
        System.out.println(countEven(a.length-1, a));

    }

    public static int findMin(int n, int[] a){
        int min  = a[0];
        for(int i = 0; i <= n; i++){
            if(min > a[i]){
                min = a[i];
            }
        }
        return min;
    }

    public static int findSum(int n, int[] a){
        int sum = 0;
        for(int i = 0; i <= n; i++){
            sum += a[i];
        }
        return sum;
    }

    public static int countEven(int n, int[] a){
        int count = 0;
        for(int i = 0; i <= n; i++){
            if(a[i] % 2 == 0){
                count ++;
            }
            
        }
        return count;
    }
}