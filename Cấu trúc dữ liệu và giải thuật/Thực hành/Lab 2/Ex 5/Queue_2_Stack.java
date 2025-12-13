public class Queue_2_Stack <E> implements QueueInterface <E>{
    private MyStack <E> newStack = new MyStack<>();
    private MyStack <E> oldStack = new MyStack<>();

    public Queue_2_Stack(){
    }

    public void enQueue(E item){
        while (!oldStack.isEmpty()) {
            newStack.push(oldStack.pop());
        }
        newStack.push(item);
    }
    public E deQueue(){
        if (isEmpty()) {
            throw new IllegalStateException("Queue is empty.");
        }
        shiftElement();
        return oldStack.pop();
    }
    public int size(){
        return newStack.size() + oldStack.size();
    }
    public boolean contains(E item){
        return newStack.contains(item) || oldStack.contains(item);
    }
    public void print() {
        System.out.print("Queue: ");
    
        // Create a temporary stack to reverse the order of elements
        MyStack<E> tempStack = new MyStack<>();
    
        // Transfer elements from oldStack to tempStack
        while (!oldStack.isEmpty()) {
            tempStack.push(oldStack.pop());
        }
    
        // Print elements from tempStack
        while (!tempStack.isEmpty()) {
            E item = tempStack.pop();
            System.out.print(item + " ");
            oldStack.push(item); // Return elements to oldStack
        }
    
        // Print elements from newStack (no need to reverse)
        MyStack<E> tempStack2 = new MyStack<>();
        while (!newStack.isEmpty()) {
            E item = newStack.pop();
            System.out.print(item + " ");
            tempStack2.push(item);
        }
    
        // Return elements to newStack
        while (!tempStack2.isEmpty()) {
            newStack.push(tempStack2.pop());
        }
    
        System.out.println();
    }


    public boolean isEmpty(){
        if(newStack.isEmpty() && oldStack.isEmpty()) return true;
        return false;
    }
    public E getFront(){
        if (isEmpty()) {
            throw new IllegalStateException("Queue is empty.");
        }
        shiftElement();
        return oldStack.getPeek();
    }

    public void shiftElement(){
        if(oldStack.isEmpty()){
            while (!newStack.isEmpty()){
                oldStack.push(newStack.pop());
            }
        }
    }

}