public class Excercise_3 {
    public static void main (String[] agrs) {
        String a = new String("Khuu Trung Duong");

        System.out.println(reverse(a));
    }


    public static String reverse(String x){
        x = x.trim();
        MyStack <Character> stack = new MyStack<>();

        for (char c : x.toCharArray()){
            stack.push(c);
        }

        StringBuffer reverseStr = new StringBuffer();
        while(!stack.isEmpty()){
            reverseStr.append(stack.pop());
        }

        return reverseStr.toString();
    }
}