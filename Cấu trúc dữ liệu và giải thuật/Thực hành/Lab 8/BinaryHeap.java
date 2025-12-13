import java.util.NoSuchElementException;

public class BinaryHeap {
    int [] heap;
    int currSize;
    int maxSize; 
    int[] maxArr;

    public BinaryHeap(int max){
        heap = new int[max];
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

    private void swap(int i, int j){
        int temp = heap[i];
        heap[i] = heap[j];
        heap[j] = temp;
    }

    private void shiftUp(int child){
        int parentIndex = parent(child);
        while(child != 0 && heap[parentIndex] < heap[child]){
            swap(child, parentIndex);
            child = parentIndex;
            parentIndex = parent(child);
        }
    }

    public void insert(int key){
        if(currSize == maxSize){
            throw new NoSuchElementException("Overflow Exception");
        }
        heap[currSize] = key;
        shiftUp(currSize);
        currSize += 1;   
    }

    public int extractMax(){
        if(currSize == 0){
            throw new NoSuchElementException("Underflow Exception");
        }
        int max = heap[0];
        swap(0, currSize-1);
        heap[currSize-1] = 0;
        currSize -= 1;
        shiftDown(0);
        return max;
    }

    private void shiftDown(int i){
        while (i <= currSize){
            int max = heap[i];
            int maxIndex = i;

            if(left(i) < currSize && max < heap[left(i)]){
                max = heap[left(i)];
                maxIndex = left(i);
            }

            if(right(i) < currSize && max < heap[right(i)]){
                max = heap[right(i)];
                maxIndex = right(i);
            }

            if(maxIndex != i){
                swap(i, maxIndex);
                i = maxIndex;
            }else 
                break;
        }
    }


    public void print(){
        for(int i = 0; i < maxSize; i++){
            System.out.print(heap[i]+ " ");
        }
    }

}