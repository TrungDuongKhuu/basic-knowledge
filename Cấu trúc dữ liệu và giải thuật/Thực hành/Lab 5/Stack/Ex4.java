import java.util.Stack;

public class Ex4 {
    public static void main(String[] args) {
        System.out.println(reverseSentence("Duong like apple"));
    }
    public static String reverseSentence(String s){
        String result = "";
        String[] arr = s.split(" ");
        Stack <String> stack = new Stack<>();
        for(String o : arr){
            stack.push(o);
        }
        while(!stack.isEmpty()){
            result += stack.pop() + " ";
        }
        return result;
    }
}
