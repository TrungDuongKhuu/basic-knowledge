import java.util.Scanner;
public class Excercise_4 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.println("Enter a sequence of characters:");
        String input = scanner.nextLine();

        if (isBalanced(input)) {
            System.out.println("The parentheses, braces, and curly braces are balanced.");
        } else {
            System.out.println("The parentheses, braces, and curly braces are not balanced.");
        }

        scanner.close();
    }

    public static boolean isBalanced (String x){
        MyStack <Character> stack = new MyStack<>();

        for (char c : x.toCharArray()){
            switch(c){
                case '(':
                    stack.push('(');
                    break;
                case '[':
                    stack.push('[');
                    break;
                case '{':
                    stack.push('{');
                    break;
                case ')':
                    if(stack.isEmpty() || stack.pop() != '('){
                        return false;
                    }
                    break;
                case ']':
                    if(stack.isEmpty() || stack.pop() != '['){
                        return false;
                    }
                    break;
                case '}':
                    if(stack.isEmpty() || stack.pop() != '{'){
                        return false;
                    }
                    break;
            }
        }
        return stack.isEmpty();
    }
}
