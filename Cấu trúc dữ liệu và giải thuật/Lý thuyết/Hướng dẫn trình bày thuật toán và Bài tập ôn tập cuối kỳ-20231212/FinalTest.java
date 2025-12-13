import java.util.*;

import org.w3c.dom.Node;
public class FinalTest {
    public static void main (String agrs[]){
        int[] a = {89, 40, 46, 55, 54, 5, 50, 73, 23, 47};
        bubbleSort(a);
        System.out.println(Arrays.toString(a));
        selectionSort(a);
        System.out.println(Arrays.toString(a));
        insertionSort(a);
        System.out.println(Arrays.toString(a));

        int b = 1001;
        System.out.println(binaryRecur(1001));
        // int d = binaryRecur(b);
        // System.out.println(dec2hex(d));
        int c = 12345;
        reverseRecur(c);
    }

    /// Cau 1
    public static void bubbleSort (int[] a){
        for (int i  = 0; i < a.length - 1; i++){
            for(int j = 0; j < a.length - i - 1; j++){
                if(a[j] > a[j+1]){
                    int temp = a[j];
                    a[j] = a[j+1];
                    a[j + 1] = temp;
                }
            }
        }
    }

    public static void selectionSort (int[] a){
        for(int i = 0; i < a.length - 1; i++){
            int min_idx = i;
            for (int j  = i + 1; j < a.length; j++){
                if(a[min_idx] > a[j]){
                    min_idx = j;
                }
            }
            int temp = a[i];
            a[i] = a[min_idx];
            a[min_idx] = temp;
        }
    }

    public static void insertionSort (int[] a){
        int key; 
        for (int i = 1; i < a.length; i++){
            key = a[i];
            int j = i - 1;
            while(j >= 0 && a[j] > key){
                a[j+1] = a[j];
                j = j - 1; 
                a[j + 1] = key; 
            }
        }
    }

    /// Cau 2
    public static String binaryRecur(int a){
        return a > 0 ? 
            binaryRecur(a/2) + "01".charAt(a%2): "";   
    }

    public static String reverseRecur(int a){
        return a > 0 ? 
            reverseRecur(a/10) + charAt(a%2): "";   
    }
    
    // public static int countLeaves(Node root){
    //     if(root == null) return 0;
    //     if(root.left == null && root.right == null) return 1;
    //     int leftLeave = countLeaves(root.left);
    //     int rightLeave = countLeaves(root.right);
    //     return leftLeave + rightLeave;
    // }

    // public static int subtreeSize(Node root){
    //     if(root == null) return 0;
    //     int leftSize = 0;
    //     int rightSize = 0;

    //     if(root.left != null){
    //         leftSize = subtreeSize(root.left);
    //     }
    //     if(root.right != null){
    //         rightSize = subtreeSize(root.right);
    //     }
    //     return 1 + leftSize + rightSize;
    // }

    public static String dec2hex(int a){
        return a > 0 ? 
            dec2hex(a/16) + "0123456789ABCDEF".charAt(a%16):"";
    }

    public int countNodesWithOneChild(Node root) {
    if (root == null) {
        return 0;
    }

    int leftCount = countNodesWithOneChild(root.left);
    int rightCount = countNodesWithOneChild(root.right);

    if ((root.left != null && root.right == null) || (root.left == null && root.right != null)) {
        return 1 + leftCount + rightCount;
    } else {
        return leftCount + rightCount;
    }

    public int maxOfLevel(Node root, int level) {
        if (root == null) {
            return -1;
        }
    
        if (level == 0) {
            return root.key;
        }
    
        int leftMax = maxOfLevel(root.left, level - 1);
        int rightMax = maxOfLevel(root.right, level - 1);
    
        return Math.max(leftMax, rightMax);
    }
    public int sumOneChildNodesAtOddLevel(Node root) {
    return sumOneChildNodesAtOddLevelHelper(root, 0);
}

    private int sumOneChildNodesAtOddLevelHelper(Node node, int currentLevel) {
    if (node == null) {
        return 0;
    }

    int leftSum = sumOneChildNodesAtOddLevelHelper(node.left, currentLevel + 1);
    int rightSum = sumOneChildNodesAtOddLevelHelper(node.right, currentLevel + 1);

    // Kiểm tra nút có một con và nằm ở mức lẻ không
    if ((node.left != null && node.right == null || node.left == null && node.right != null)
            && currentLevel % 2 == 1) {
        return node.key + leftSum + rightSum;
    } else {
        return leftSum + rightSum;
    }
}

}

}
