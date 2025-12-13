public class IntLinkedList implements ListInterface{
    private Node head;

    public IntLinkedList(){
        this.head = null;
    }

    @Override
    public void addFirst(int data){
        if(head == null){
            head = new Node (data, null);
        }else{
            Node newNode = new Node(data, head);
            head = newNode;
        }
    }
    @Override
    public boolean addLast(int data){
        Node tmp = head;

        if(head == null){
            addFirst(data);
            return true;
        } 

        while (tmp != null){
            if(tmp.getData()==data){
                return false;
            }
            if(tmp.getNext() == null){
                tmp.setNext(new Node(data, null));
                return true;
            }
            tmp = tmp.getNext();
        }

        return false;
    }

    @Override
    public boolean removeAt(int position){
        int count = 1;
        Node prev = null;
        Node curr = head;

        if(head == null) return false;

        if(count == position){
            head = head.getNext();
            return true;
        }
        while (curr != null){
            if(count==position){
                prev.setNext(curr.getNext());
                return true;
            }
            prev = curr;
            curr = curr.getNext();
            count++;
        }
        return false;
    }

    @Override
    public int countOdd(){
        int count = 0;
        Node tmp = head;
        while (tmp != null){
            if(tmp.getData()%2!=0){
                count++;
            }
            tmp = tmp.getNext();
        }
        return count;
    }

    @Override
    public int searchKey(int key){
        int count = 1;
        Node tmp = head;

        if(head == null) return -1;

        while (tmp != null){
            if(tmp.getData() == key){
                return count;
            }
            tmp = tmp.getNext();
            count++;
        }
        return -1;

    }
    public boolean checkSorted(){
        if(head == null) return false;

        if(head.getNext()==null) return true;

        return ascendingSort() || descendingSort();
    }

    public boolean ascendingSort(){
        Node curr = head;
        Node afterCurr = curr.getNext();
        while(curr.getNext() != null){
            if(afterCurr.getData() < curr.getData()){
                return false;
            }
            curr = curr.getNext();
            afterCurr = curr.getNext();
        }
        return true;
    }

    public boolean descendingSort(){
        Node curr = head;
        Node afterCurr = curr.getNext();
        while(curr.getNext() != null){
            if(afterCurr.getData() > curr.getData()){
                return false;
            }
            curr = curr.getNext();
            afterCurr = curr.getNext();
        }
        return true;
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
