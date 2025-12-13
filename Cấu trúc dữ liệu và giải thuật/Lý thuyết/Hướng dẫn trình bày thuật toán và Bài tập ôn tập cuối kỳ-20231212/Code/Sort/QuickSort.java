import java.util.Arrays;
import java.util.Random;

public class QuickSort {
    public static void main (String[] agrs){

        Random rand = new Random();
        // int[] numbers = new int[10];

        // for(int i = 0; i < numbers.length; i++){
        //     numbers[i] = rand.nextInt(10);
        // }
        int[] numbers = {46, 56, 59, 5, 45, 29, 16, 63, 52, 27, 47, 20, 21, 4, 26};

        System.out.println("Before: ");
        System.out.println(Arrays.toString(numbers));

        System.out.println("Sort: ");
        quickSort(numbers);

        System.out.println("After: ");
        System.out.println(Arrays.toString(numbers));
    }

    private static void quickSort(int [] array){
        quickSort(array, 0, array.length-1);
    }

    private static void quickSort(int[] array,int lowIndex,int highIndex){
        if(lowIndex >= highIndex){
            return;
        }
        int pivotIndex = new Random().nextInt(highIndex - lowIndex) + lowIndex;
        int pivot = array[pivotIndex];
        swap(array, pivotIndex, highIndex);

        int leftPointer = partition(array, lowIndex, highIndex, pivot);

        quickSort(array, lowIndex, leftPointer - 1);
        quickSort(array, leftPointer + 1, highIndex);
    }

    private static int partition(int[] array, int lowIndex, int highIndex, int pivot){
        int leftPointer = lowIndex;
        int righPointer = highIndex;

        while(leftPointer < righPointer){
            while (array[leftPointer] <= pivot && leftPointer < righPointer){
                leftPointer++;
            }
            while (array[righPointer] >= pivot && leftPointer < righPointer){
                righPointer--;
            }
            swap(array, leftPointer, righPointer);
        }
        swap(array, leftPointer, highIndex);
        return leftPointer;
    }

    // private static void quickSort(int[] arrays, int lowIndex, int highIndex){
        
    //     if(lowIndex >= highIndex){
    //         return;
    //     }
    //     int pivot = arrays[highIndex];
    //     int leftPointer = lowIndex;
    //     int righPointer = highIndex;

    //     while (leftPointer < righPointer){
    //         while(arrays[leftPointer] <= pivot && leftPointer < righPointer){
    //             leftPointer++;
    //         }
    //         while(arrays[righPointer] >= pivot && leftPointer < righPointer){
    //             righPointer--;
    //         }
    //         swap(arrays, leftPointer, righPointer);
    //     }
    //     swap(arrays, leftPointer, highIndex);

    //     quickSort(arrays, lowIndex, leftPointer - 1);
    //     quickSort(arrays, leftPointer + 1, highIndex);
    // }


    private static void swap (int[] array, int lowIndex, int highIndex){
        int temp = array[lowIndex];
        array[lowIndex] = array[highIndex];
        array[highIndex] = temp;
    }
}
