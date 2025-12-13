import java.util.Scanner;
public class Excercise_6 {
    public static void main (String[] agrs){
        Scanner scanner = new Scanner(System.in);
        System.out.println("Enter a sequence of characters:");
        String input = scanner.nextLine();

        if (isStackPalindrome(input)) {
            System.out.println("The input is palindrome");
        } else {
            System.out.println("The input is not palindrome");
        }

        if (isQueuePalindrome(input)) {
            System.out.println("The input is palindrome");
        } else {
            System.out.println("The input is not palindrome");
        }

        scanner.close();
    }


    public static boolean isStackPalindrome(String x){
        x = x.replaceAll("[ ,.!?]", "").toLowerCase();
        MyStack <Character> stack = new MyStack<>();
        for (char c : x.toCharArray()){
            stack.push(c);
        }
        stack.print();
        for (char c: x.toCharArray()){
            if(stack.isEmpty() || stack.pop() != c){
                return false;
            }
            
        }
        return true;
    }

    public static boolean isQueuePalindrome(String x){
        x = x.replaceAll("[ ,.!?]", "").toLowerCase();
        MyQueue <Character> queue = new MyQueue<>();
        for (char c : x.toCharArray()){
            queue.enQueue(c);
        }

        queue.print();
        for (int i = x.length() - 1; i >= 0; i--){
            char c = x.charAt(i);
            if(queue.isEmpty() || queue.deQueue() != c){
                return false;
            }
            
        }
        return true;
    }
}
