import java.io.FileNotFoundException;
import java.util.*;
import java.io.File;
public class Main {
    public static void main(String[] args) {
        AdjacencyMatrix AM = new AdjacencyMatrix(7);

        AM.addEdge(0, 1, 1);
        AM.addEdge(0, 2, 1);
        AM.addEdge(1, 2, 1);
        AM.addEdge(1, 3, 1);
        AM.addEdge(2, 4, 1);
        AM.addEdge(3, 4, 1);
        AM.addEdge(4, 5, 1);
        AM.addEdge(5, 6, 1);
        AM.addEdge(6, 5, 1);

        AM.printGraph();

        System.out.println(AM.countVertices());
        System.out.println(AM.countEdges());
        System.out.println(AM.neighborVertex(2));
        System.out.println(AM.checkExistence(2, 6));

        System.out.println("Ex 4: ");
        AM.convertToAL().printGraph();

        System.out.println("Ex 5a: ");
        AM.BFS(0);
        System.out.println();

        System.out.println("Ex 5b: ");
        AM.DFS_recur(0);

        System.out.println("Ex 5c: ");
        AM.DFS_stack(0);
        System.out.println();
        
        System.out.println("Ex 5d: ");
        System.out.println(AM.isReachable(0, 6));

        System.out.println("/////////////////////////////////////////");
        
        AdjacencyList AL = new AdjacencyList(7);
        AL.addEdge(0, 1);
        AL.addEdge(0, 2);
        AL.addEdge(1, 0);
        AL.addEdge(1, 2);
        AL.addEdge(1, 3);
        AL.addEdge(2, 0);
        AL.addEdge(2, 1);
        AL.addEdge(2, 4);
        AL.addEdge(3, 1);
        AL.addEdge(3, 4);
        AL.addEdge(4, 2);
        AL.addEdge(4, 3);
        AL.addEdge(4, 5);
        AL.addEdge(5, 4);
        AL.addEdge(5, 6);
        AL.addEdge(6, 5);

        AL.printGraph();

        System.out.println(AL.countVertices());
        System.out.println(AL.countEdges());
        System.out.println(AL.neighborVertex(2));

        System.out.println(AL.checkExistence(2, 4));
        System.out.println(AL.checkExistence(2, 6));

        EdgeList EL = new EdgeList();

        EL.addEdge(2, 1, 2);
        EL.addEdge(4, 0, 1);
        EL.addEdge(4, 0, 2);
        EL.addEdge(6, 0, 3);
        EL.addEdge(6, 0, 4);
        EL.addEdge(8, 2, 3);
        EL.addEdge(9, 3, 4);

        EL.printGraph();

        System.out.println(EL.countVertices());
        System.out.println(EL.countEdges());
        System.out.println(EL.neighborVertex(2));
        System.out.println(EL.neighborVertex(0));
        System.out.println(EL.checkExistence(2, 3));
        System.out.println(EL.checkExistence(2, 4));
    }

    public static AdjacencyList readGraphFromFileAL(String path){
        try{
            File f = new File(path);
            Scanner sc = new Scanner(f);
            int v = Integer.parseInt(sc.nextLine());
            AdjacencyList temp = new AdjacencyList(v);

            while (sc.hasNextLine()) {
                String[] data = sc.nextLine().split(" ");
                int i = Integer.parseInt(data[0]);
                for(int j = 1; j< data.length; j ++){
                    int u = Integer.parseInt(data[j]);
                    temp.addEdge(i, u);
                }
            }
            sc.close();
            return temp;
        } catch(FileNotFoundException e){
            e.printStackTrace();
        }
        return null;
    }
}
