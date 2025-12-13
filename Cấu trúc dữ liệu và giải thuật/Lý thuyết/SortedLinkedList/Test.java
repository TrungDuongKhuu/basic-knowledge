public class Test {
    public static void main (String[] args){
        SortedLinkedList list = new SortedLinkedList();
        System.out.println(list.remove(3));
        list.print();
        list.add(9);
        list.add(8);
        list.add(2);
        list.add(1);
        list.add(99);
        list.add(55);
        list.add(1);

        list.print();

        System.out.println(list.remove(10));
        System.out.println(list.remove(3));
        System.out.println(list.remove(4));
        System.out.println(list.remove(1));
        System.out.println(list.remove(15));
        System.out.println(list.remove(9));
        list.print();
    }
}
