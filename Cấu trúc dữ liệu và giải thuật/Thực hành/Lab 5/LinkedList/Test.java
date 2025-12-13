public class Test {
    public static void main(String[] args){
        IntLinkedList list = new IntLinkedList();

        list.addFirst(6);
        list.addFirst(5);
        list.addFirst(4);
        list.addFirst(3);
        list.addFirst(2);
        list.addFirst(1);



        // list.print();
        // System.out.println(list.addLast(10));
        // System.out.println(list.addLast(10));
        list.print();

        // System.out.println(list.removeAt(1));
        // list.print();

        // System.out.println(list.countOdd());
        // System.out.println(list.searchKey(8));

        System.out.println(list.checkSorted());

    }
}
