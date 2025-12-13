import java.util.*;


public class RandomNumber {
    public static void main (String[] agrs){
        
        Random rand = new Random();
        int[] numbers = new int[20];

        for(int i = 0; i < numbers.length; i++){
            numbers[i] = rand.nextInt(100);
        }
        printArray(numbers);
    }
    public static void printArray(int[] a){
        for (int i = 0; i < a.length; i++){
            System.out.print(a[i]+",");
        }
    }
}
 