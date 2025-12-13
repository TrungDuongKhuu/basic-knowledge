import java.util.LinkedList;
import java.util.Queue;

public class BST{
    Node root;

    public BST(){
        this.root = null;
    }


    // Insert 
    public void insert(Integer key){
        root = insert(root, key);
    }

    private Node insert(Node x, Integer key){
        if(x  == null){
            return new Node(key);
        }
        int cmp = key.compareTo(x.key);
        if(cmp < 0){
            x.left = insert(x.left, key);
        }else if(cmp >= 0){
            x.right = insert(x.right, key);
        }else{
            x.key = key;
        }
        return x;
    }

    // Tree traversal
    // Pre_order
    public void NLR (){
        NLR(root);
    }

    private void NLR(Node x){
        if(x != null){
            System.out.print(x.key + " --> ");
            NLR(x.left);
            NLR(x.right);
        }
    }

    // In_order 
    public void LNR (){
        LNR (root);
    }
    private void LNR (Node x){
        if(x != null){
            LNR(x.left);
            System.out.print(x.key + " --> ");
            LNR(x.right);
        }
    }

    // Post_order 
    public void LRN (){
        LRN(root);
    }

    private void LRN (Node x){
        if(x != null){
            LRN(x.left);
            LRN(x.right);
            System.out.print(x.key + " --> ");
            
        }
    }

    // Search
    public boolean search(Integer key){
        root = search(root, key);
        if(root != null) {
            return true;
        }
        else 
            return false;

    }

    private Node search(Node x, Integer key){
        if(x == null || key.compareTo(x.key) == 0){
            return x;
        }
        int cmp = key.compareTo(x.key);
        if(cmp >= 0){
            return search(x.right, key);
        }else return search(x.left, key);

    }

    // Find min and max in tree
    public Node min(){
        return min(root);
    }
    private Node min(Node x){
        if(x.left == null){
            return x;
        }
        else return min(x.left);
    }

    public Node max(){
        return max(root);
    }

    private Node max(Node x){
        if(x.right == null){
            return x;
        }
        else return min(x.right);

    }

    // Delete min 
    public Node deleteMin(){
        return deleteMin(root);
    }

    private Node deleteMin(Node x){
        if(x.left == null){
            return x.right;
        }
        x.left = deleteMin(x.left);
        return x;
    }


    public void delete(Integer key){
        delete(root, key);
    }

    private Node delete (Node x, Integer key){
        if(x == null) return null;
        int cmp = key.compareTo(x.key);
        if(cmp < 0){
            x.left = delete(x.left, key);
        }
        else if (cmp > 0 ){
            x.right = delete(x.right, key);
        }
        else {
            if(x.right == null){
                return x.left;
            }
            if(x.left == null){
                return x.right;
            }
            x.key = min(x.right).key;
            x.right = deleteMin(x.right);
        }
        return x;
    }

    /////////////////////////////////////////////////////////////
    // Exercise 3 - 12
    // Ex 3
    public void descendingOrder(){
        descendingOrder(root);
    }

    private void descendingOrder (Node x){
        if(x != null){
            descendingOrder(x.right);
            System.out.print(x.key + " --> ");
            descendingOrder (x.left);
        }
    }

    // Ex 4
    public boolean contains(Integer key) {
        root = search(root, key);
        if(root != null) {
            return true;
        }
        else 
            return false;
    }

    // Ex 5 
    public Node deleteMax(){
        return deleteMax(root);
    }

    private Node deleteMax(Node x){
        if(x.right == null){
            return x.left;
        }
        x.right = deleteMax(x.right);
        return x;
    }

    // Ex 6 
    public void delete_pre(Integer key){
        delete_pre(root, key);
    }

    private Node delete_pre (Node x, Integer key){
        if(x == null) return null;
        int cmp = key.compareTo(x.key);
        if(cmp < 0){
            x.left = delete(x.left, key);
        }
        else if (cmp > 0){
            x.right = delete(x.right, key);
        }
        else {
            if(x.right == null){
                return x.left;
            }
            if(x.left == null){
                return x.right;
            }
            x.key = max(x.left).key;
            x.left = deleteMax(x.left);
        }
        return x;
    }

    // Ex 7 
    public int height(){
        if(root == null){
            return 0;
        }else{
            Node newNode = root;
            return height(newNode);
        }
    }

    private int height(Node newNode){
        int heightRight = 0;
        int heightLeft = 0;
        if(newNode.left != null){
            heightLeft = height(newNode.left);
        }
        if(newNode.right != null){
            heightRight = height(newNode.right);
        }
        if(heightLeft> heightRight){
            return heightLeft +1;
        }else{
            return heightRight + 1;
        }
    }


    // Ex 8
    public Integer sum(){
        return sum(root);
    }

    private Integer sum (Node x){
        int sum, sumLeft, sumRight;
        sum = sumLeft = sumRight = 0;
        if(x == null){
            return 0;
        }
        else{
            if(x.left != null){
                sumLeft = sum(x.left);
                if(x.key % 2 == 0){
                    sum +=  x.key;
                }
            }
            if(x.right != null){
                sumRight = sum(x.right);
            }
            sum = x.key + sumLeft + sumRight;
            return sum;
        }
    }

    // Ex 9 
    public Integer sumEven() {
        return sumEven(root);
    }

    private Integer sumEven(Node x){
        int sum = 0;
        if(x == null){
            return 0;
        }
        else{
            sum += sumEven(x.left);
            if(x.key % 2 == 0){
                sum += x.key;
            }
            sum += sumEven(x.right);
        }
        return sum;
    }

    // Ex 10 
    public int countLeaves() {
        return countLeaves(root);
    }

    private int countLeaves(Node x){
        if(x == null){
            return 0;
        }else{
            if(x.left == null && x.right == null){
                return 1;
            }
            return countLeaves(x.left) + countLeaves(x.right);
        }
    }

    // Ex 11
        public int sumEvenKeysAtLeaves() {
        return sumEvenKeysAtLeaves(root);
    }

    private int sumEvenKeysAtLeaves(Node x){
        if(x == null){
            return 0;
        }else{
            if(x.left == null && x.right == null){
                return x.key;
            }
            return sumEvenKeysAtLeaves(x.left) + sumEvenKeysAtLeaves(x.right);
        }
    }

    // Ex 12
    public void bfs() {
        if(root == null){
            return;
        }

        Queue <Node> queue = new LinkedList<>();
        queue.add(root);

        while(!queue.isEmpty()){
            Node tmp = queue.poll();
            System.out.print(tmp.key + " ");

            if (tmp.left != null) {
                queue.add(tmp.left);
            }
            if (tmp.right != null) {
                queue.add(tmp.right);
            }
        }
    }


    // print
    public void printBST(Node node, int space) {
        final int COUNT = 5; // Spaces between levels

        if (node == null)
            return;

        space += COUNT;

        printBST(node.right, space);

        System.out.print("\n");
        for (int i = COUNT; i < space; i++)
            System.out.print(" ");

        System.out.print(node.key + "\n");

        printBST(node.left, space);
    }

    public int func(Node x){
        if(x==null) return 0;
        return ((x.left != null || x.right != null) && (x != this.root) ? 1:0) + func(x.left) + func(x.right);
    }
}