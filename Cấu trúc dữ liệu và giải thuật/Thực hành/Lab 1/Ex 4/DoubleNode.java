public class DoubleNode  {
    private double data; 
    private DoubleNode next;

    public DoubleNode(){
        data = 0.0;
        next = null;
    }

    public DoubleNode (double data) {
        this.data = data;
        this.next = null;
    }

    public DoubleNode (double data, DoubleNode next){
        this.data = data;
        this.next = next;
    }

    public double getData(){
        return this.data;
    }

    public DoubleNode getNext(){
        return this.next;
    }

    public void setNext (DoubleNode  curr){
        next = curr;
    } 
}