import java.util.Arrays;

public class Test {
    public static void main(String[] args){
        CharLinkedList charList = new CharLinkedList();
        System.out.println(charList.addAfterKey('t', 'y'));
        charList.print();
        
        charList.addFirst('a');
        charList.addFirst('C');
        charList.addFirst('b');
        charList.addFirst('Q');
        charList.addFirst('D');
        charList.addFirst('b');
        charList.addFirst('y');

        charList.print();

        System.out.println(charList.addAfterKey('t', 'a'));
        charList.print();

        System.out.println(charList.addAfterKey('t', 'y'));
        charList.print();

        System.out.println(charList.largestCharPosition());
    }
}
