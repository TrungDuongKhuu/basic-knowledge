import java.util.Arrays;
import java.util.Random;

public class Sort{
    public static void main(String[] args) {
        int[] numbers = new int [10];
        Random random = new Random();
        for (int i = 0; i < numbers.length; i++){
            numbers[i] = random.nextInt(1000);
        }
        int[] a = {1,5,-9,4,-10,23,50,24,15};
        selectionSort(a);
        System.out.println(Arrays.toString(a));

        System.out.println(Arrays.toString(numbers));
        selectionSort(numbers);
        System.out.println(Arrays.toString(numbers));

        bubbleSort(a);
        System.out.println(Arrays.toString(a));

        System.out.println(Arrays.toString(numbers));
        bubbleSort(numbers);
        System.out.println(Arrays.toString(numbers));

        oldBubbleSort(a);
        System.out.println(Arrays.toString(a));

        System.out.println(Arrays.toString(numbers));
        oldBubbleSort(numbers);
        System.out.println(Arrays.toString(numbers));

        insertionSort(a);
        System.out.println(Arrays.toString(a));

        System.out.println(Arrays.toString(numbers));
        insertionSort(numbers);
        System.out.println(Arrays.toString(numbers));
    }

    public static void selectionSort(int[] a){
        for (int i = 0; i < a.length-1; i++){
            int min = a[i];
            int indexMin = i;
            for(int j = i + 1; j < a.length; j++){
                if(min > a[j]){
                    min = a[j];
                    indexMin = j;
                }
            }
            swap(a, i, indexMin);
        }
    }

    public static void bubbleSort(int[] a){
        boolean swapSomething = true; 
        while(swapSomething){
            swapSomething = false;
            for (int i = 0; i < a.length - 1; i++){
                if(a[i] > a[i+1]){
                    swapSomething = true;
                    swap(a, i, i+1);
                }
            }
        }
    }

    public static void oldBubbleSort(int[] a){
        for(int i = 0; i < a.length - 1; i++){
            for(int j = 0; j < a.length - i - 1; j++){
                if(a[j] > a[j+1]){
                    swap(a, j, j+1);
                }
            }
        }
    }

    public static void insertionSort(int[] a){
        for (int i = 1; i < a.length; i++){
            int currentValue = a[i];
            int j = i -1;
            while(j >= 0 && a[j] > currentValue){
                a[j+1] = a[j];
                j--;
            }
            a[j+1] = currentValue;
        }
    }

    public static void swap(int[] a, int i, int j){
            int temp = a[i];
            a[i] = a[j];
            a[j] = temp;
    }
}