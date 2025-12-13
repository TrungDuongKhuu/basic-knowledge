import java.util.NoSuchElementException;
import java.util.ArrayList;

public class BinaryHeap {
    ArrayList<Person> heap;
    int currSize;
    int maxSize; 

    public BinaryHeap(int max){
        heap = new ArrayList<>(max);
        currSize = 0;
        this.maxSize = max;
    }


    private int parent(int i){
        return (i-1)/2;
    }

    private int left(int i){
        return (2*i)+1;
    }
    
    private int right(int i){
        return (2*i)+2;
    }

    private void swap(int i, int j) {
        Person temp = heap.get(i);
        heap.set(i, heap.get(j));
        heap.set(j, temp);
    }
    
    private void shiftUp(int i) {
        int parentIndex;
        while (i > 0 && heap.get(parentIndex = parent(i)).priority < heap.get(i).priority) {
            swap(i, parentIndex);
            i = parentIndex;
        }
    }
    

    public void insert(Person key) {
        if (currSize == maxSize) {
            throw new NoSuchElementException("Overflow Exception");
        }
        heap.add(key);
        shiftUp(currSize);
        currSize += 1;
    }

    public Person extractMax() {
        if (currSize == 0) {
            throw new NoSuchElementException("Underflow Exception");
        }
        Person max = heap.get(0);
        swap(0, currSize - 1);
        heap.remove(currSize - 1);
        currSize -= 1;
        shiftDown(0);
        return max;
    }

    private void shiftDown(int i) {
        int maxIndex;
        while ((maxIndex = i) < currSize) {
            int leftIndex = left(i);
            int rightIndex = right(i);

            if (leftIndex < currSize && heap.get(leftIndex).priority > heap.get(maxIndex).priority) {
                maxIndex = leftIndex;
            }

            if (rightIndex < currSize && heap.get(rightIndex).priority > heap.get(maxIndex).priority) {
                maxIndex = rightIndex;
            }

            if (maxIndex != i) {
                swap(i, maxIndex);
                i = maxIndex;
            } else {
                break;
            }
        }
    }


    public void print(){
        for(int i = 0; i < maxSize; i++){
            System.out.print(heap.get(i)+ " ");
        }
    }

}