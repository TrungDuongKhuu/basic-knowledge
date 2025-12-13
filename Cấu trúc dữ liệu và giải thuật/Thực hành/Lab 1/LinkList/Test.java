import java.util.NoSuchElementException;
public class Test {
    public static void main(String[] args) {
        // Create a new instance of MyLinkedList
        MyLinkList<Integer> myList = new MyLinkList<>();

        // Add elements to the list
        myList.addFirst(1);
        myList.addLast(2);
        myList.addLast(3);
        myList.addLast(4);

        // Print the list
        System.out.println("Initial List:");
        myList.print();

        // Test removeFirst
        myList.removeFirst();
        System.out.println("List after removing first element:");
        myList.print();

        // Test removeLast
        myList.removeLast();
        System.out.println("List after removing last element:");
        myList.print();

        // Test removeAfter
        Node<Integer> node = myList.getHead();
        myList.removeAfter(node);
        System.out.println("List after removing element after head:");
        myList.print();

        // Check the size
        System.out.println("Size of the list: " + myList.size());

        // Check if the list contains an element
        int elementToCheck = 3;
        System.out.println("Does the list contain " + elementToCheck + "? " + myList.contains(elementToCheck));

        // Get the first element
        try {
            int firstElement = myList.getFirst();
            System.out.println("First element in the list: " + firstElement);
        } catch (NoSuchElementException e) {
            System.out.println("The list is empty.");
        }
        // Find a node after which you want to add an element
        Node<Integer> nodeToInsertAfter = myList.getHead(); // Insert after the head in this example

        // Add an element after the specified node
        int elementToAdd = 2;
        myList.addAfter(nodeToInsertAfter, elementToAdd);

        // Print the list again to see the result
        System.out.println("List after adding " + elementToAdd + " after head:");
        myList.print();
    }
}
