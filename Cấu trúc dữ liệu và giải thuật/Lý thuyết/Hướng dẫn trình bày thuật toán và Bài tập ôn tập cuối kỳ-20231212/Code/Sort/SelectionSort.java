import java.util.Arrays;
public class SelectionSort{
    public static void main (String[] agrs){
        int[] a = {89, 40, 46, 55, 54, 5, 50, 73, 23, 47};
        System.out.println(Arrays.toString(a));
        selectionSort(a);
        System.out.println("Selection Sort");
        System.out.println(Arrays.toString(a));


    }

    public static void selectionSort(int a[]){
        for(int i = 0; i < a.length - 1; i++){
            int min_idx = i; 
            for(int j = i+1; j < a.length; j++){
                if(a[j] < a[min_idx]){
                    min_idx = j;
                }
            }
            int temp = a[i];
            a[i] = a[min_idx];
            a[min_idx] = temp;
            System.out.println(Arrays.toString(a));
        }
    }
}