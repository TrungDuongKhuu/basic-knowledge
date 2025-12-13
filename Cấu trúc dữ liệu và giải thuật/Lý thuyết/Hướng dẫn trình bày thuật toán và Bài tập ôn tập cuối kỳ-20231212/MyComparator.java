import java.util.Arrays;
import java.util.Comparator;

public class MyComparator implements Comparator<Integer> {
    public int compare(Integer x, Integer y) {
        // Define custom comparison logic
        if (x % 2 == 0 && y % 2 == 0) {  // Both are even
            return Integer.compare(x, y);
        } else if (x % 2 != 0 && y % 2 != 0) {  // Both are odd
            return Integer.compare(y, x);
        } else {
            // One is even and the other is odd
            return (x % 2 == 0) ? -1 : 1;
        }
    }

    public static void main(String[] args) {
        // Example usage:
        Integer[] numbers = {4, 2, 7, 1, 8, 5, 6, 3};
        Arrays.sort(numbers, new MyComparator());

        System.out.println("Original array: " + Arrays.toString(numbers));
    }
}

