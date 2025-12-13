import java.util.Arrays;
import java.util.Random;

public class BubbleSort {
    public static void main (String[] agrs){
        
        Random rand = new Random();
        // int[] numbers = new int[5];

        // for(int i = 0; i < numbers.length; i++){
        //     numbers[i] = rand.nextInt(100000);
        // }
        int[] numbers = {89, 40, 46, 55, 54, 5, 50, 73, 23, 47};
        System.out.println(Arrays.toString(numbers));

        // System.out.println("Before: ");
        // System.out.println(Arrays.toString(numbers));
        // // printArray(numbers);
        // System.out.println("Sort: ");
        // bubbleSort(numbers);

        // System.out.println("After: ");
        // System.out.println(Arrays.toString(numbers));
        // // printArray(numbers);

        System.out.println("Before: ");
        System.out.println(Arrays.toString(numbers));
        // printArray(numbers);
        System.out.println("Sort: ");
        bubbleSort(numbers);

        System.out.println("After: ");
        System.out.println(Arrays.toString(numbers));
    }
    public static void bubbleSort(int[] a){
        for(int i = 0; i < a.length - 1; i++){
            for(int j = 0; j < a.length - i - 1; j++){
                if(a[j] < a[j+1]){
                    int temp = a[j];
                    a[j] = a[j+1];
                    a[j+1] = temp;
                }
            }
            System.out.println(Arrays.toString(a));
        }
    }

    public static void effBubbleSort(int[] a){
        boolean swapSomething = true;
        while(swapSomething){
            swapSomething = false;
            for (int i = 0; i < a.length - 1; i++){
                if(a[i] > a[i+1]){
                    swapSomething = true;
                    int temp = a[i];
                    a[i] = a[i+1];
                    a[i+1] = temp;
                }
            }
            System.out.println(Arrays.toString(a));
        }
    }
    public static void printArray(int[] a){
        for (int i = 0; i < a.length; i++){
            System.out.println(a[i]);
        }
    }
}
