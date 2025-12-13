import java.lang.Math;
public class Ex1{
    public static void main(String[] args) {
        System.out.println("Product: " +pro_recur(2,3));
        System.out.println("Bin to Dec: "+bin2dec(10101100, 0));
        System.out.println("Max digit: "+maxDigit(103456));
        int[] a = {2,7,-3,-99,-3, 1};
        System.out.println("Max element: "+ maxElement(a, a.length-1));
        System.out.println("Search position: "+search(a, a.length-1, 5));
        System.out.println("Last even position: "+findLastEvenPosition(a, a.length-1));

    }

    public static double pro_recur(int a, int b){
        if(b == 0){
            return 0;
        }
        return a + pro_recur(a, b - 1);
    }

    public static int bin2dec(int n, int exp){
        if(n == 0){
            return 0;
        }
        return n%10 * (int) Math.pow(2.0,exp) + (bin2dec(n/10, exp+1));
    }

    public static int maxDigit(int n){
        if(n == 0){
            return n;
        }
        return n%10 > maxDigit(n/10) ? n%10 : maxDigit(n/10);
    }

    public static int maxElement(int a[], int n){
        if(n==0){
            return a[0];
        }
        return a[n] > maxElement(a, n-1) ? a[n] : maxElement(a, n - 1);
    }

    public static int search(int a[], int n, int key){
        if(n == 0 && a[0] != key){
            return -1;
        }
        return a[n] == key ? n : search(a, n - 1, key);
    }

    public static int findLastEvenPosition(int a[], int n){
        if(n==0 && a[0]%2 != 0){
            return -1;
        }
        return  a[n]%2== 0  ? n : findLastEvenPosition(a, n-1);
    }
}