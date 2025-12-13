public class Test {
    public static void main(String[] args) {
        // Create a new instance of MyLinkedList
        MyLinkList<Integer> myList = new MyLinkList<>();;

        // Add elements to the list
        myList.addFirst(99);
        myList.addLast(50);
        myList.addLast(4);
        myList.addLast(25);
        myList.print();
        System.out.println(+myList.countEven());
        System.out.println(+myList.countPrime());
        System.out.println(+myList.findMax());

        myList.sortASC();
        myList.print();

        myList.addBeforeEven(1);
        myList.print();
        myList.addBeforeEven(2);
        myList.print();
        myList.addBeforeEven(3);
        myList.print();
        myList.addBeforeEven(4);
        myList.print();
        myList.addBeforeEven(5);
        myList.print();

        myList.reverse();
        myList.print();
        

    }
}
