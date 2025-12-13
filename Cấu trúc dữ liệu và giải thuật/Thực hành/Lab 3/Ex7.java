public class Ex7 {
    public static void main (String[] agrs){
        int[] a = {-2,1,2,3,4,5,-1,6};
        System.out.println(findMin(8, a));
        System.out.println(findSum(8, a));
        System.out.println(countEven(8, a));

    }

    public static int findMin(int n, int[] a){
        if(n == 0)
            return a[0];
        int result = findMin(n-1, a);
        return result < a[n-1] ? result : a[n-1];
    }

    public static int findSum(int n, int[] a){
        if(n == 0)
            return 0;
        int result = a[n-1];
        return result + findSum(n-1, a);
    }

    public static int countEven(int n, int[] a){
        if(n == 0)
            return 0;
        int last = a[n-1];
        int count = (last % 2 == 0) ? 1:0;
        return count + countEven(n-1, a);
    }
}
