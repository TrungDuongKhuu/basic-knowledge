public class SortedLinkedList {
    private Node head; 
    private int numNode;

    public SortedLinkedList(){
        head = null;
        numNode = 0;
    }

    // public void add(int data) {
    //     Node newNode = new Node(data);
    //     numNode++;
    
    //     if (head == null || data < head.getData()) {
    //         newNode.setNext(head);
    //         head = newNode;
    //     } else {
    //         Node prevNode = null;
    //         Node currNode = head;
    
    //         while (currNode != null && data >= currNode.getData()) {
    //             prevNode = currNode;
    //             currNode = currNode.getNext();
    //         }
    
          
    //         prevNode.setNext(newNode);
    //         newNode.setNext(currNode);
    //     }
    // }

    public void add (int data){
        Node newNode = new Node(data);
        newNode.setNext(head);
        head = newNode;
        numNode++;
        boolean swapped;
        do {
            swapped = false;
            Node current = head;
            Node previous = null;
            while (current.getNext() != null) {
                if (current.getData() > current.getNext().getData()) {
                    // Swap nodes
                    Node temp = current;
                    current = current.getNext();
                    temp.setNext(current.getNext());
                    current.setNext(temp);
                    if (previous == null) {
                        head = current;
                    } else {
                        previous.setNext(current);
                    }
                    swapped = true;
                }
                previous = current;
                current = current.getNext();
            }
        } while (swapped);
    }
    public boolean remove(int data){
        // Node temp = head; 
        Node preNode = null;
        Node currNode = head;
        if(head == null){
            return false;
        }
        if(currNode.getData() == data){
            head = currNode.getNext();
            numNode--;
            return true;
        }else{
            while (currNode.getNext() != null){
                if(currNode.getData()==data){
                    preNode.setNext(currNode.getNext());
                    numNode--;
                    return true;
                }
                preNode = currNode;
                currNode = currNode.getNext();
            }
        }
        return false;

    }

    public void print(){
        if(head != null){
            Node tmp = head;
            System.out.print("List: " +tmp.getData());
            tmp = tmp.getNext();
            while (tmp != null){
                System.out.print("--> " +tmp.getData());
                tmp = tmp.getNext();
            }
            System.out.println();
        }
        else {
            System.out.println("List is empty");
        }
    }
}
