import java.util.Random;

public class MergeSort {
    public static void main (String[] agrs){

        Random rand = new Random();
        // int[] numbers = new int[100];

        // for(int i = 0; i < numbers.length; i++){
        //     numbers[i] = rand.nextInt(100000);
        // }
        int[] numbers = {1,2,5,7,9,3,-1,-9};
        System.out.println("Before: ");
        printArray(numbers);

        mergeSort(numbers);

        System.out.println("After: ");
        printArray(numbers);

    }

    public static void mergeSort(int[] inputArray){
        int inputLengh = inputArray.length;

        if(inputLengh < 2){
            return;
        }

        int mixIndex = inputLengh/2;
        int[] leftHaft = new int[mixIndex];
        int[] rightHaft = new int[inputLengh - mixIndex];

        for(int i = 0; i < mixIndex; i++){
            leftHaft[i] = inputArray[i];
        }

        for(int i = mixIndex; i < inputLengh; i++){
            rightHaft[i-mixIndex] = inputArray[i];
        }

        mergeSort(leftHaft);
        mergeSort(rightHaft);

        sort(inputArray, leftHaft, rightHaft);
    }

    public static void sort(int[] inputArray, int[] leftHaft, int[] rightHaft){
        int i = 0, j = 0, k = 0;
        int leftSize = leftHaft.length;
        int rightSize = rightHaft.length;

        while (i < leftSize && j < rightSize){
            if(leftHaft[i] <= rightHaft[j]){
                //chỉ cần đổi dấu là có thể sắp xếp từ lớn đến bé
                inputArray[k] = leftHaft[i];
                i++;
            }else{
                inputArray[k] = rightHaft[j];
                j++;
            }
            k++;
        }

        while(i < leftSize){
            inputArray[k] = leftHaft[i];
            i++;
            k++;
        }

        while(j < rightSize){
            inputArray[k] = rightHaft[j];
            j++;
            k++;
        }
    }

    public static void printArray(int[] a){
        for (int i = 0; i < a.length; i++){
            System.out.println(a[i]);
        }
    }
}
