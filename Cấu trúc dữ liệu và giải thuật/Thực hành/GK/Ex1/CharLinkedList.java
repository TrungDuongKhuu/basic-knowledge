public class CharLinkedList implements ListInterface{
    private Node head; 

    public CharLinkedList(){
        head = null;
    }

    @Override 
    public Node getHead(){
        return head;
    }

    @Override
    public void addFirst(char data){
        if(head == null){
            head = new Node(data, null);
        }else{
            Node newNode = new Node(data, head);
            head = newNode;
        }
    }

    @Override
    public boolean addAfterKey(char data, char key){
        if(head == null){
            return false;
        }
        Node tmp = head;
        while(tmp != null){
            if(tmp.getData()== key){
                Node newNode = new Node(data, tmp.getNext());
                tmp.setNext((newNode));
                return true;
            }
            tmp = tmp.getNext();
        }
        return false;
    }

    @Override
    public int largestCharPosition(){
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
