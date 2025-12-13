import java.util.NoSuchElementException;
public class MyLinkedList <E> implements ListInterface <E> {
    private Node <E> head;
    private int numNode;

    public MyLinkedList(){
        this.head = null;
        numNode = 0;
    }

    // public E removeCurr(Node <E> curr)throws NoSuchElementException{
    //     if(curr == null){
    //         throw new NoSuchElementException
    //         ("Can't remove element from an empty list");
    //     }
        
    //     Node <E> preNode = null;
    //     Node <E> delNode = head;
    //     if(delNode == curr){
    //         head = head.getNext();
    //         numNode--;
    //         return delNode.getData();
    //     }
    //     while(delNode.getNext() != null){
    //         preNode = delNode;
    //         delNode = delNode.getNext();
    //     }
    //     if(delNode == curr){
    //         preNode.setNext(delNode.getNext());
    //         numNode--;
    //         return delNode.getData();
    //     }
    // }

    @Override
    public E removeCurr(Node<E> curr) throws NoSuchElementException{
        if (head == null) {
            throw new NoSuchElementException("Can't remove element from an empty list");
        }
        Node <E> tmp = head;
        if(tmp.getData() == curr.getData()){
            numNode--;
            return removeFirst();
        }
        while(tmp.getNext() != null){
            if(tmp.getNext().getData()==curr.getData()){
                numNode--;
                return removeAfter(tmp);
            }
            tmp = tmp.getNext();
        }
        throw new NoSuchElementException("Can find to remove ");
    }
    
    public E removeFirst () throws NoSuchElementException{
        if(head == null) {
            throw new  NoSuchElementException ("Can't remove element from an empty list");
        }
        else {
            Node <E> temp = head;
            head = head.getNext();
            numNode--;
            return temp.getData();
        }
    }

    public void add(E item){
        if(head == null){
            head = new Node <E> (item, head);
            numNode++;
        }else {
            Node <E> tmp = head; 
            while (tmp.getNext() != null){
                tmp = tmp.getNext();
            }
            tmp.setNext(new Node<E>(item));
            numNode++;
        }
    }
    
    public E removeAfter (Node <E> curr) throws NoSuchElementException{
        if(curr == null) {
            throw new NoSuchElementException ("Can't remove element from an empty list");
        }
        else {
            Node <E> delNode = curr.getNext();
            if(delNode != null){
                curr.setNext(delNode.getNext());
                numNode--;
                return delNode.getData();
            }
            else {
                throw new NoSuchElementException("No next node to remove");
            }
        }
    }

    public void print(){
        if(head != null){
            Node <E> tmp = head;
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
