public class NonRecursive {
    public static void main (String[] agrs){
        int n = 3;
        int result = stack_P(n);
        System.out.println("Recursive Result: " + result);
    }

    public static int stack_P (int n){
        if(n==1){
            return 3;  
        }else {
            MyStack <Integer> stack = new MyStack<>();
            stack.push(3);

            for (int i = 2; i <= n; i++){
                int prev = stack.getPeek();
                int curr = pow(2,i) + pow(i,2) + prev;
                stack.push(curr);
            }
            return stack.getPeek();
        }
    }
    public static int pow(int x, int n){
        if(n == 1){
            return x;
        }else {
            return x * pow(x, n-1);
        }
    }
}
