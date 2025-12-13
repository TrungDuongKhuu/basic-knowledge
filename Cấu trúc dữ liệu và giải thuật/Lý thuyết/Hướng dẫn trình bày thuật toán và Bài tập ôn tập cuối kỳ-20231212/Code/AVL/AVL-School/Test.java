public class Test {
    public static void main (String[] args){
        AVL createTree = new AVL();
        //8 3 4 7 6 15 9 16 1
        createTree.insert(createTree.root,8);
        createTree.insert(createTree.root,3);
        createTree.insert(createTree.root,4);
        createTree.insert(createTree.root,7);
        createTree.insert(createTree.root,6);
        createTree.insert(createTree.root,15);
        createTree.insert(createTree.root,9);
        createTree.insert(createTree.root,16);
        createTree.insert(createTree.root,1);
        createTree.printBST(createTree.root, 0);
        System.out.println("AVL's height: "+createTree.height());


        
    }
}