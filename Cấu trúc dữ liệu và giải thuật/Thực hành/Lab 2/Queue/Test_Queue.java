public class Test_Queue {
    public static void main(String[] args) {
        MyQueue<Integer> queue = new MyQueue<>();

        queue.enQueue(1);
        queue.enQueue(2);
        queue.enQueue(3);
        queue.print();

        System.out.println("Queue Front: " + queue.getFront());

        int removedItem = queue.deQueue();
        System.out.println("Removed Item: " + removedItem);
        System.out.println("Queue Front after Dequeue: " + queue.getFront());
        queue.print();
    }
}