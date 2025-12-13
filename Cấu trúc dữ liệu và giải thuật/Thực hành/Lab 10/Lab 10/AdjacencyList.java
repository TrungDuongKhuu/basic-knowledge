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

    public int countConnectedComponents() {
        boolean[] visited = new boolean[V];
        int count = 0;
        for (int i = 0; i < V; i++) {
            if (!visited[i]) {
                DFS(i, visited);
                count++;
            }
        }
        return count;
    }

    private void DFS(int i, boolean[] visited) {
        visited[i] = true;

        for (Integer neighbor : adj.get(i)) {
            if (!visited[neighbor]) {
                DFS(neighbor, visited);
            }
        }
    }
    public int theUserHasMostFriend(){
        int maxEdges = -1;
        int vertexWithMaxEdges = -1;
        
        for (int i = 0; i < V; i++) {
            int numEdges = adj.get(i).size();
            if (numEdges > maxEdges) {
                maxEdges = numEdges;
                vertexWithMaxEdges = i;
            }
        }
        return vertexWithMaxEdges;
    }
        
    
    public LinkedList<Integer> listFriends(){
        int maxEdges = -1;
        int vertexWithMaxEdges = -1;
        
        for (int i = 0; i < V; i++) {
            int numEdges = adj.get(i).size();
            if (numEdges > maxEdges) {
                maxEdges = numEdges;
                vertexWithMaxEdges = i;
            }
        }
        return adj.get(vertexWithMaxEdges);
    }

    public String theMost(){
        return theUserHasMostFriend()+" "+ listFriends().toString();
    }

    public String sameFriendsOfTwoUser(int u, int v){
        LinkedList<Integer> listU = adj.get(u);
        LinkedList<Integer> listV = adj.get(v);
        HashSet<Integer> temp = new HashSet<>();
        if(listU.size() < listV.size()){
            for (Integer i : listU){
                if(listV.contains(i)){
                    temp.add(i);
                }
            }
        }else {
            for (Integer j : listV){
                if(listU.contains(j)){
                    temp.add(j);
                }
            }
        }

        return temp.toString();
    }


}

