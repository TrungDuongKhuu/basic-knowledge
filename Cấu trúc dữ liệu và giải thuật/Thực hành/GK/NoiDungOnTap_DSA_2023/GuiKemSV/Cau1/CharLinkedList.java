public class CharLinkedList implements ListInterface{
    private Node head;

    public CharLinkedList(){
        head = null;
    }

    public Node getHead(){
        return head;
    }

    public void addFirst(char data){
        head = new Node(data, head);
    }

    public boolean addAfterFirstKey(char data, char key){
        if(head == null) return false;
        Node tmp = head; 
        while (tmp != null){
            if(tmp.getData() == key){
                tmp.setNext(new Node(data,tmp.getNext()));
                return true;
            }
            tmp = tmp.getNext();
        }
        return false;
    }

    public int largestCharPostition(){
        if(head == null){
            return -1;
        }
        
        Node tmp = head;
        char max = tmp.getData();
        int maxPosition = 0;
        int currentPosition = 0;
    
        while (tmp != null) {
            if (tmp.getData() > max) {
                max = tmp.getData();
                maxPosition = currentPosition;
            }
            tmp = tmp.getNext();
            currentPosition++;
        }
    
        return maxPosition;
    }

    public void print(){
        Node tmp = head; 
        while(tmp != null){
            System.out.print(tmp.getData()+" --> ");
            tmp = tmp.getNext();
        }
        System.out.println();
    }
}
