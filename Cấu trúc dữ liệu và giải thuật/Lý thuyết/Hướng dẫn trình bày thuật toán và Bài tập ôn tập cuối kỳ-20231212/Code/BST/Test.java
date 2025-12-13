public class Test {
    public static void main (String[] args){
        BST createTree = new BST();
        //8 3 4 7 6 15 9 16 1
        createTree.insert(8);
        createTree.insert(3);
        createTree.insert(4);
        createTree.insert(7);
        createTree.insert(6);
        createTree.insert(15);
        createTree.insert(9);
        createTree.insert(16);
        createTree.insert(1);
        System.out.println(createTree.func(createTree.root));


        System.out.println(createTree.height()); 
        System.out.println(createTree.sum());
        System.out.println(createTree.sumEven());
        System.out.println(createTree.countLeaves());
        System.out.println(createTree.sumEvenKeysAtLeaves());
        createTree.bfs();
        createTree.printBST(createTree.root, 0);

        createTree.LNR();
        System.out.println();

        // createTree.delete(8);
        // createTree.LNR();
        // System.out.println();

        createTree.delete_pre(8);
        createTree.LNR();
        System.out.println();

        System.out.println("The BST Created with input data in Pre_order (NLR): "); 
        createTree.NLR();
        System.out.println();

        System.out.println("The BST Created with input data in In_order (LNR): "); 
        createTree.LNR();
        System.out.println();

        System.out.println("The BST Created with input data in Post_order (LRN): "); 
        createTree.LRN();
        System.out.println();
        System.out.println("The BST Created with input data in in descending order (RNL): "); 
        createTree.descendingOrder();
        System.out.println();

        System.out.println(createTree.contains(1));
        System.out.println(createTree.contains(12));


    }
}