public class Test {
    public static void main(String[] args) {
        MyDoubleLinkedList myList = new MyDoubleLinkedList();

        myList.add(10.0);
        myList.add(20.0);
        myList.add(30.0);

        myList.print();

        System.out.println(myList.find(2));

        System.out.println(myList.remove(20));
        myList.print();
        System.out.println(myList.remove(5));
        

    }
}
