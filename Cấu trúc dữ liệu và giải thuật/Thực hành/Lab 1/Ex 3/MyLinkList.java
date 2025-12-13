import java.util.NoSuchElementException;
public class MyLinkList <E> implements ListInterface <E> {
    private Node <E> head;
    private int numNode;

    public MyLinkList(){
        head = null;
        numNode = 0;
    }

    @Override 
    public void addFirst(E item){
        head = new Node <E> (item, head);
        numNode++;
    }

    @Override 
    public void addAfter (Node <E> curr, E item){
        if(curr == null){
            addFirst(item);
        }else{
            Node <E> newNode = new Node <E> (item, curr.getNext());
            curr.setNext(newNode);
            numNode++;
        }
    }

    @Override
    public void addLast(E item){
        if (head == null){
            addFirst(item);
        }else {
            Node <E> tmp = head;
            while (tmp.getNext() != null){
                tmp = tmp.getNext();
            }
            Node <E> newNode = new Node <E> (item, null);
            tmp.setNext(newNode);
            numNode++;
        }
    }

    @Override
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
    
    @Override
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

    @Override
    public E removeLast() throws NoSuchElementException{
        if(head == null) {
            throw new NoSuchElementException ("Can't remove element from an empty list");
        }else{
            Node <E> preNode = null;
            Node <E> delNode = head;
            if(delNode.getNext() == null){
                return removeFirst();
            }
            while (delNode.getNext() != null){
                preNode = delNode;
                delNode = delNode.getNext();
            }
            preNode.setNext(delNode.getNext());
            numNode--;
            return delNode.getData();   
        }
    }

    @Override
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

    @Override
    public boolean isEmpty(){
        if(numNode == 0 ) return true;
        return false;
    }

    @Override
    public E getFirst() throws NoSuchElementException{
        if(head == null){
            throw new NoSuchElementException ("Can't get element from an empty list");
        }else{
            return head.getData();
        }
    }

    @Override
    public Node <E> getHead(){
        return head;
    }

    @Override
    public int size(){
        return numNode;
    }

    @Override 
    public boolean contains(E item){
        Node <E> tmp = head;
        while(tmp != null){
            if(tmp.getData().equals(item)){
                return true;
            }
            tmp = tmp.getNext();
        }
        return false;
    }


    //Ex 3 

    public int countEven(){
        if(head == null){
            throw new NoSuchElementException ("Can't get element from an empty list");
        }
        int count = 0;
        Node <E> tmp = head; 
        while (tmp != null){
            int tmpInt = (int) tmp.getData();
            if(tmpInt % 2 == 0){
                count++;
            }
            tmp = tmp.getNext();
        }
        return count;
    }

    public static boolean isPrime(int n) {
        if (n <= 1) {
            return false;
        }
        for (int i = 2; i <= Math.sqrt(n); i++) {
            if (n % i == 0) {
                return false;
            }
        }
        return true;
    }
    public int countPrime(){
        if(head == null){
            throw new NoSuchElementException ("Can't get element from an empty list");
        }
        int count = 0;
        Node <E> tmp = head; 
        while (tmp != null){
            int tmpInt = (int) tmp.getData();
            if(isPrime(tmpInt)){
                count++;
            }
            tmp = tmp.getNext();
        }
        return count;
    }

    public void addBeforeEven(E x){
        Node <E> newNode = new Node<>(x);
        if(head == null){
            head = newNode;
            return;
        }
        if (head.getData() instanceof Integer && 
        (Integer) head.getData() % 2 == 0) {
            newNode.setNext(head);
            head = newNode;
            return;
        }
        Node<E> current = head;

        
        while (current.getNext() != null && 
        !(current.getNext().getData() instanceof Integer && 
        (Integer) current.getNext().getData() % 2 == 0)) {
            current = current.getNext();
        }

        newNode.setNext(current.getNext());
        current.setNext(newNode);
    }

    public int findMax(){
        if(head == null){
            throw new NoSuchElementException ("Can't get element from an empty list");
        }
        Node <E> tmp = head; 
        int tmpMax = (int) tmp.getData();
        while (tmp != null){
            int tmpInt = (int) tmp.getData();
            if(tmpMax < tmpInt){
                tmpMax = tmpInt;
            }
            tmp = tmp.getNext();
        }
        return tmpMax;
    }

    public void reverse(){
        Node <E> prev = null;
        Node <E> current = head;
        Node <E> next = null;

        while (current != null){
            next = current.getNext();
            current.setNext(prev);
            prev = current;
            current = next;
        }
        head = prev;
    }

    public void sortASC(){
        if(head == null){
            throw new NoSuchElementException ("Can't sort element from an empty list");
        }
        boolean swapped;
        do {
            swapped = false;
            Node <E> current = head;
            Node <E> previous = null;
            while (current.getNext() != null) {
                int currInt = (int) current.getData();
                int currIntNext = (int) current.getNext().getData();
                if (currInt > currIntNext) {
                    // Swap nodes
                    Node <E>  temp = current;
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
}