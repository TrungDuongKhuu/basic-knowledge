import java.util.NoSuchElementException;
public class Test {
    public static void main(String[] args) {
        MyLinkedList<Integer> myList = new MyLinkedList<>();
        
        Node<Integer> removeNode = new Node<>(1);
       try {
            Integer removedData = myList.removeCurr(removeNode);
            System.out.println("Removed node with data: " + removedData);
            myList.print(); // In danh sách đã xóa
        } catch (NoSuchElementException e) {
            System.out.println(e.getMessage());
        }
    
        myList.add(1);
        myList.add(2);
        myList.add(3);
        myList.print();

        try {
            Integer removedData = myList.removeCurr(removeNode);
            System.out.println("Removed node with data: " + removedData);
            myList.print(); // In danh sách đã xóa
        } catch (NoSuchElementException e) {
            System.out.println(e.getMessage());
        }


    }
}
