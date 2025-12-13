public class Test {
    public static void main(String[] args) {
        Queue_2_Stack<Integer> queue = new Queue_2_Stack<>();

        queue.enQueue(1);
        queue.enQueue(2);
        queue.enQueue(3);
        queue.print();

        System.out.println("Dequeue: " + queue.deQueue());
        queue.print();

        queue.enQueue(4);
        queue.print();

        System.out.println("Peek: " + queue.getFront()); // Peek: 2
        System.out.println("Size: " + queue.size()); // Size: 3
    }
}
