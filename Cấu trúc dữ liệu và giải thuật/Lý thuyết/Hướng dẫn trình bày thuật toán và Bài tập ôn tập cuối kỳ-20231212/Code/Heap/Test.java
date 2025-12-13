public class Test {
    public static void main(String[] args) {
        BinaryHeap heap = new BinaryHeap(10);
        
        int[] arr = {20, 30, 10, 50, 40, 45, 12};
        
        heapSortMaxToMin(arr, heap);
        printArr(arr);
        System.out.println();
        // 20, 30, 10, 50, 40, 45, 12
        heap.insert(20);
        heap.insert(30);
        heap.insert(10);
        heap.insert(50);
        heap.insert(40);
        heap.insert(45);
        heap.insert(12);
        heap.print();
        // 50 40 45 20 30 10 12 0 0 0 
        // 45 40 12 20 30 10 0 0 0 0 
        // 40 30 12 20 10 0 0 0 0 0 


        System.out.println();

        heap.extractMax();
        heap.print();
        System.out.println();

        heap.extractMax();
        heap.print();
        System.out.println();

        heap.extractMax();
        heap.print();
        System.out.println();


        // Ex 3
        BinaryHeap heapEx = new BinaryHeap(20);
        int[] ex3 = {15, 23, 18, 63, 21, 35, 36, 21, 66, 12, 42, 35, 75, 23, 64, 78, 39};
        heapSortMaxToMin(ex3, heapEx);
        printArr(ex3);
        System.out.println();
    }





    public static void heapSortMaxToMin(int[] arr, BinaryHeap a) {
        int n = arr.length;

        for (int i = 0; i < n; i++) {
            a.insert(arr[i]);
        }
    
        for (int i = 0 ; i < n ; i++) {
            arr[i] = a.extractMax();
        }
    }
    
    public static void printArr(int [] arr){
        for(int i = 0; i < arr.length; i++){
            System.out.print(arr[i] + " ");;
        }
    }
}
