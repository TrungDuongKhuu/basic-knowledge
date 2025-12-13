public class Main {
    public static void main(String[] args) {
        CharLinkedList list = new CharLinkedList();
        System.out.println(list.addAfterFirstKey('d', 'a'));
        list.addFirst('a');
        list.addFirst('b');
        list.addFirst('c');
        list.addFirst('A');
        list.addFirst('C');
        list.addFirst('a');

        list.print();

        System.out.println(list.addAfterFirstKey('d', 'a'));
        System.out.println(list.addAfterFirstKey('e', 'C'));

        list.print();
        list.addFirst('g');
        list.print();
        System.out.println(list.largestCharPostition());
    }
}
