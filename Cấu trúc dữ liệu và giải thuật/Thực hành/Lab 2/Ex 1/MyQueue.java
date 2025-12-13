import java.util.NoSuchElementException;
public class MyQueue <E> extends MyLinkList <E> implements QueueInterface <E>{
    private Node <E> front;
    private Node <E> rear;
    private int numNode;

    public MyQueue(){
        front = null;
        rear = null;
        numNode = 0;
    }

    @Override
    public void enQueue (E item){
        Node <E> newNode = new Node<>(item);
        if(isEmpty()){
            front = newNode;
            rear = newNode;
            numNode++;
        } else {
            rear.setNext(newNode);
            rear = newNode;
            numNode++;
        }
    }

    @Override 
    public E deQueue(){
        if(isEmpty()){
            throw new NoSuchElementException("Can't remove from empty queue");
        } 
        E tmp = front.getData();
        front = front.getNext();
        numNode--;
        if (front == null){
            rear = null;
        }
        return tmp;
    }

    @Override
    public int size(){
        return numNode;
    }

    @Override
    public boolean contains(E item){
        Node <E> tmp = front;
        while (tmp != null){
            if(tmp.getData().equals(item)){
                return true;
            }
            tmp= tmp.getNext();
        }
        return false;
    }

    @Override
    public void print(){
        if(front != null){
            Node <E> tmp = front;
            System.out.print("Queue: " +tmp.getData());
            tmp = tmp.getNext();
            while (tmp != null){
                System.out.print("--> " +tmp.getData());
                tmp = tmp.getNext();
            }
            System.out.println();
        }
        else {
            System.out.println("Queue is empty");
        }
    }

    @Override
    public boolean isEmpty(){
        if(numNode == 0 ) return true;
        return false;
    }

    @Override
    public E getFront(){
        if(front == null){
            throw new NoSuchElementException("Can't get front from empty queue");
        }
        return front.getData();
    }
}
