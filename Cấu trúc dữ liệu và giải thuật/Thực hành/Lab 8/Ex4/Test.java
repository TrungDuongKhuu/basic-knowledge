public class Test {

    public static void main(String[] args) {
        // Create a priority queue
        BinaryHeap priorityQueue = new BinaryHeap(10);

        // Example 1
        priorityQueue.insert(new Person("Alex", 3));
        priorityQueue.insert(new Person("Bob", 2));
        priorityQueue.insert(new Person("David", 6));
        priorityQueue.insert(new Person("Susan", 1));
        print(priorityQueue);
        System.out.println();

        // Example 2
        priorityQueue.insert(new Person("Mike", 5));
        priorityQueue.insert(new Person("Kevin", 4));
        print(priorityQueue);
        System.out.println();

        // Example 3
        priorityQueue.insert(new Person("Helen", 0));
        priorityQueue.insert(new Person("Paul", 8));
        priorityQueue.insert(new Person("Iris", 7));
        print(priorityQueue);
        System.out.println();
    }

    public static void print(BinaryHeap priorityQueue){
        int size = priorityQueue.currSize;
        System.out.print("Dequeued: ");
        for (int i = 0; i < size; i++) {
            Person dequeuedPerson = priorityQueue.extractMax();
            System.out.print(dequeuedPerson + ", ");
        }
    }
}

