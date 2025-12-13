public class Test_Stack{
    public static void main (String[] agrs){
        MyStack <Integer> mystack = new MyStack<Integer>();
        mystack.push(1);
        mystack.push(56);
        mystack.push(99);
        mystack.push(49);
        mystack.print();
        System.out.println(mystack.pop());
        System.out.println(mystack.contains(1));
        System.out.println(mystack.contains(20));
        mystack.print();
        System.out.println(mystack.getPeek());
        mystack.print();
    }
}