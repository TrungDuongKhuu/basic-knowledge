import java.util.Stack;
public class Ex1_2{
    public static void main(String[] agrs){
        String exp = "a+b*c-d*e"; 
        String e = "3+1-1*8";
        System.out.println(InfixToPostfix(exp)); 
        System.out.println(InfixToPostfix(e)); 
        System.out.println(calculate(InfixToPostfix(e))); 
    }
    

    public static String InfixToPostfix(String s){

        String resultString ="";

        Stack<Character> stack = new Stack<>();

        for(int i = 0; i < s.length(); i++){
            char c = s.charAt(i);

            if(Character.isLetterOrDigit(c) ){
                resultString +=c;
            }else if(c=='('){
                stack.push(c);
            }else if (c== ')'){
                while(!stack.isEmpty() && stack.peek() != '('){
                    resultString += stack.peek();
                    stack.pop();
                }
                stack.pop();
            }else {
                while(!stack.isEmpty() && precedence(c) <= precedence(stack.peek())){
                    resultString += stack.peek();
                    stack.pop();
                }
                stack.push(c);
            }
        }

        while (!stack.isEmpty()){
            if(stack.peek()=='('){
                return "Invalid Expression";
            }
            resultString += stack.peek();
            stack.pop();
        }

        return resultString;
    }

    private static int precedence (char c){
        switch(c){
            case '+':
            case '-':
                return 1;
            case '*':
            case '/':
                return 2;
            case '^':
                return 3;
        }
        return -1;
    }


    public static int calculate(String x){
        Stack<Integer> stack = new Stack<>();
        for (int i = 0; i < x.length(); i++){
            char s = x.charAt(i);
            if(Character.isDigit(s)){
                stack.push(Integer.parseInt(String.valueOf(s)));
            }else{
                int a = stack.pop();
                int b = stack.pop();
                int c = 0;
                switch(s){
                    case '+':
                        c = b+a;
                        stack.push(c);
                        break;

                    case '-':
                        c = b-a;
                        stack.push(c);
                        break;
                    case '*':
                        c = a*b;
                        stack.push(c);
                        break;
                    case'/':
                        c = b/a;
                        stack.push(c);
                        break;
                }
            }
        }
        return stack.pop();
    }
}