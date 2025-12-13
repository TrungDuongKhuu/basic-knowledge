import java.util.Stack;

public class Ex3{
    public static void main(String[] args) {
        System.out.println(palindrome(101));
        System.out.println(palindrome(256652));
        System.out.println(palindrome(1221));
        System.out.println(palindrome(121));
        System.out.println(palindrome(12));
    }

    public static boolean palindrome(int n){
        Stack <Character> stack = new Stack<>();
        String tmp = String.valueOf(n);
        String result = "";
        for (int i = 0; i < tmp.length(); i++){
            stack.push(tmp.charAt(i));
        }
        while(!stack.isEmpty()){
            result += stack.pop();
        }
        if(result.equals(tmp)){
            return true;
        }
        return false;
    }
}
