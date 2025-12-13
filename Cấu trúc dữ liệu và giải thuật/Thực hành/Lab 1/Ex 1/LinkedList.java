public class LinkedList {
    private Node head; 
    private int numNode;

    public LinkedList(){
        head = null;
        numNode = 0;
    }

    public void add (Fraction data){
        Node newNode = new Node(data);
        if(head == null){
            head = newNode;
            numNode++;
        } else {
            Node temp = head; 
            while (temp.getNext() != null){
                temp = temp.getNext();
            }
            temp.setNext(newNode);
            numNode++;
        }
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
