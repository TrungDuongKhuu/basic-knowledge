import java.util.NoSuchElementException;
public class MyDoubleLinkedList implements DoubleListInterface {
    private DoubleNode head;
    private int numNode; 

    public MyDoubleLinkedList(){
        head =null;
        numNode = 0;
    }

    @Override
    public void add (double data){
        DoubleNode newNode = new DoubleNode(data);
        if(head == null){
            head = newNode;
            numNode++;
        } else {
            DoubleNode temp = head; 
            while (temp.getNext() != null){
                temp = temp.getNext();
            }
            temp.setNext(newNode);
            numNode++;
        }
    }

    @Override 
    public double remove (double data){
        if(head == null){
            throw new NoSuchElementException("Can't remove element from an empty list");
        }

        if (head.getData() == data) {
            double removedValue = head.getData();
            head = head.getNext();
            numNode--;
            return removedValue;
        }
    
        DoubleNode previous = head;
        DoubleNode current = head.getNext();
    
        while (current != null) {
            if (current.getData() == data) {
                double removedValue = current.getData();
                previous.setNext(current.getNext());
                numNode--;
                return removedValue;
            }
            previous = current;
            current = current.getNext();
        }
    
        throw new NoSuchElementException("Cannot find in list");
    }

    @Override 
    public boolean find (double data){
        DoubleNode findNode = new DoubleNode(data);
        if(head == null){
            throw new NoSuchElementException("Can't find element from an empty list");
        }
        
        DoubleNode tmp = head; 
        while (tmp.getNext() != null){
            if(tmp.getData()==findNode.getData()){
                return true;
            }
            tmp = tmp.getNext();
        }
        return false;
    }

    public void print(){
        if(head != null){
            DoubleNode tmp = head;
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
