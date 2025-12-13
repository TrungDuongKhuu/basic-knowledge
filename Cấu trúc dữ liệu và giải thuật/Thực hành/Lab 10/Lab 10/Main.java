import java.util.*;
import java.io.*;

public class Main {
    public static void main(String[] args) {
        String url = "facebook_combined.txt";
        EdgeList a = readGraphFromFileEL(url);
        AdjacencyList AL = a.convertAL();
        System.out.println("number of vertices: " + a.countVertices());
        System.out.println("number of edges: " + a.countEdges());
        System.out.println("count the components of graph: " + AL.countConnectedComponents());
        System.out.println("find the user that has the most friends: " + AL.theUserHasMostFriend());
        System.out.println("find list friends the user that has the most friends: " + AL.listFriends());
        System.out.println("The user has most friends: " +AL.theMost());
        System.out.println("the list of mutual friends between user u and user v: " +AL.sameFriendsOfTwoUser(2, 20));
        // AL.printGraph();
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
                for(int j = 1; j < data.length; j ++){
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

    public static EdgeList readGraphFromFileEL(String path){
        try{
            File f = new File(path);
            Scanner sc = new Scanner(f);

            EdgeList temp = new EdgeList();

            while(sc.hasNextLine()){
                String[] data = sc.nextLine().split(" ");
                int w = Integer.parseInt(data[0]);
                int u = Integer.parseInt(data[1]);
                temp.addEdge(w, u);
            }
            sc.close();
            return temp;
        } catch (FileNotFoundException e){
            e.printStackTrace();
        }
        return null;
    }
}
