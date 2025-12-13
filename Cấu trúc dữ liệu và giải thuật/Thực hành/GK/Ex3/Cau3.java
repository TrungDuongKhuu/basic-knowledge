import java.util.Stack;;
public class Cau3{
    public static void main (String[] args){
        String[] expression = {"3", "4", "+", "2", "1", "+", "-"};
        System.out.println(calculate(expression));
    }

    public static int calculate (String[] expression){
        Stack<Integer> stack = new Stack<>();
        for (String s : expression){
            if(isNumber(s)){
                stack.push(Integer.parseInt(s));
            }else{
                int a = stack.pop();
                int b = stack.pop();
                int c = 0;
                switch(s){
                    case "+":
                        c = b+a;
                        stack.push(c);
                        break;

                    case "-":
                        c = b-a;
                        stack.push(c);
                        break;
                    case "*":
                        c = a*b;
                        stack.push(c);
                        break;
                    case"/":
                        c = b/a;
                        stack.push(c);
                        break;
                }
            }
        }
        return stack.pop();
    }

    private static boolean isNumber(String str){
        return str.matches("0|([1-9][0-9]*)");
    }
}