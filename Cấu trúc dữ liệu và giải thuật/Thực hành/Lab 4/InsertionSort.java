import java.util.Arrays;

public class InsertionSort {
    public static void main (String[] agrs){
        int[] a = {89, 40, 46, 55, 54, 5, 50, 73, 23, 47};

        System.out.println(Arrays.toString(a));

        insertionSort(a);
        System.out.println("Insertion Sort");
        
        System.out.println(Arrays.toString(a));
        
    }
        public static void insertionSort(int[] a){
        int key; 
        for (int i = 1; i < a.length; i++){
            key = a[i];
            int j = i-1;
            while (j >= 0 && a[j] < key){
                a[j+1] = a[j];
                j = j - 1;
                a[j+1] = key;
            }
            System.out.println(Arrays.toString(a));
        }
    }
}
