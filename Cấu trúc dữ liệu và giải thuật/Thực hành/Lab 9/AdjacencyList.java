import java.util.*;

public class AdjacencyList {
    private int V;
    private ArrayList<LinkedList <Integer> > adj;

    public AdjacencyList(int v){
        V= v;
        adj = new ArrayList<LinkedList <Integer>>();
        for(int i = 0; i < v; i++)
            adj.add(new LinkedList <Integer>());
    }

    public void addEdge(int u, int v){
        adj.get(u).add(v);
    }

    public void printGraph(){
        for(int i = 0; i < V; i++){
            System.out.print("Vertex" +i+ ": ");
            System.out.print("head");
            for(Integer v: adj.get(i)){
                System.out.print("-->" + v);
            }
            System.out.println();
        }
    }

    //////////////////////////////////////////////////////////
    ////// Excersise 2
    public int countVertices(){
        return V;
    }

    public int countEdges(){
        int count = 0; 
        for (LinkedList<Integer> i : adj){
            count += i.size();
        }
       return count/2;
    }

    public LinkedList <Integer> neighborVertex(int u){
        return adj.get(u);
    }

    public boolean checkExistence(int u, int v){
        return adj.get(u).contains(v);
    }
}

