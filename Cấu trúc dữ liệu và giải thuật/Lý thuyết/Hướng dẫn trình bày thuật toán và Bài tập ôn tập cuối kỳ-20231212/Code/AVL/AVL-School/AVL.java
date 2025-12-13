public class AVL extends BST{

    public AVL(){
        super();
    }


    public int max (int a, int b){
        return a > b ? a : b;
    }

    public int height(Node x){
        if(x == null){
            return 0;
        }
        return x.height;
    }

    
    // AVL 
    public boolean checkBalance(Node x){
        return Math.abs(height(x.left) - height(x.right)) <= 1 ? true : false;
    }

    public Node rotateLeft(Node x){
        Node y = x.right;
        x.right = y.left;
        y.left = x;


        x.height = max(height(y.left), height(y.right)) + 1;
        y.height = max(height(x.left), height(x.right)) + 1;
        return y;
    }


    public Node rotateRight(Node y){
        Node x = y.left;
        Node T2 = x.right;

        x.right = y;
        y.left = T2;

        x.height = max(height(y.left), height(y.right)) + 1;
        y.height = max(height(x.left), height(x.right)) + 1;
        return x;
    }
    public int bf(Node x){
        if(x == null){
            return 0;
        }
        return height(x.left) - height(x.right);
    }

    public Node balance(Node x){
        if(bf(x) == 2){
            if(bf(x.left) == -1){
                x.left = rotateLeft(x.left);
            }
            x = rotateRight(x);
        } else if(bf(x) == -2){
            if(bf(x.right) == 1){
                x.right = rotateRight(x.right);
            }
            x = rotateLeft(x);
        }
        return x;
    }

    
    public void insert(Integer key){
        root = insert(root, key);
    }

    public Node insert (Node x, Integer key){
        super.insert(key);
        balance(x);
        return x;
    }

    
}
