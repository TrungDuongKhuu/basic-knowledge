public class Node {
    private Fraction data; 
    private Node next;

    public Node(){
        data = null;
        next = null;
    }

    public Node (Fraction data) {
        this.data = data;
        this.next = null;
    }

    public Node (Fraction data, Node next){
        this.data = data;
        this.next = next;
    }

    public Fraction getData(){
        return this.data;
    }

    public Node getNext(){
        return this.next;
    }

    public void setNext (Node curr){
        next = curr;
    } 
}