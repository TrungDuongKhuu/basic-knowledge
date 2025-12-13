import java.util.NoSuchElementException;
public class MyStack <E> extends MyLinkList <E> implements StackInterface <E>{
    private MyLinkList <E> list;

    public MyStack(){
        list = new MyLinkList<E> ();
    }

    @Override
    public void push (E item){
        list.addFirst(item);
    }

    @Override
    public E pop() throws NoSuchElementException{
        return list.removeFirst();
    }

    @Override
    public int size(){
        return list.size();
    }

    @Override 
    public boolean contains(E item){
        Node <E> tmp = list.getHead();
        while(tmp != null){
            if(tmp.getData().equals(item)){
                return true;
            }
            tmp = tmp.getNext();
        }
        return false;
    }

    @Override
    public void print(){
        if(list.getHead() != null){
            Node <E> tmp = list.getHead();
            System.out.print("Stack: " +tmp.getData());
            tmp = tmp.getNext();
            while (tmp != null){
                System.out.print("--> " +tmp.getData());
                tmp = tmp.getNext();
            }
            System.out.println();
        }
        else {
            System.out.println("Stack is empty");
        }
    }

    @Override
    public boolean isEmpty(){
        if(list.size() == 0) return true;
        return false;
    }

    public E getPeek() throws NoSuchElementException{
        if(list.getHead() == null){
            throw new NoSuchElementException("Stack is empty");
        }
        return list.getFirst();
        

    }

}