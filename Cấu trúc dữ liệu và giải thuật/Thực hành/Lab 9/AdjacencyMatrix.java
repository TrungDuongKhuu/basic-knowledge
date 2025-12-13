import java.util.ArrayList;
import java.util.LinkedList;
import java.util.Queue;
import java.util.Stack;

public class AdjacencyMatrix{
    private int[][] adj; 
    private final int NUMBER_OF_VERTICES;

    public AdjacencyMatrix(int vertices){
        NUMBER_OF_VERTICES = vertices;
        adj = new int[NUMBER_OF_VERTICES][NUMBER_OF_VERTICES];
    }

    public void addEdge(int vertexSource, int vertexDestination, int weight){
        try{
            adj[vertexSource][vertexDestination] = weight;
            adj[vertexDestination][vertexSource] = weight;
        } catch(ArrayIndexOutOfBoundsException indexBounce){
            System.out.println("The vertex is invalid");
        }
    }

    public void printGraph(){
        for (int i = 0; i < NUMBER_OF_VERTICES; i++){
            for(int j = 0; j < NUMBER_OF_VERTICES; j++){
                System.out.print(adj[i][j] + " ");
            }
            System.out.println();
        }
    }

    public void BFS(int s){
        boolean visited[] = new boolean[NUMBER_OF_VERTICES];

        Queue <Integer> queue = new LinkedList<Integer>();

        visited[s] = true;
        queue.offer(s);

        while(!queue.isEmpty()){
            int x = queue.poll();
            System.out.print(x + " ");

            for (int i = 0; i < NUMBER_OF_VERTICES; i++){
                if(adj[x][i]!= 0 && visited[i]== false){
                    queue.offer(i);
                    visited[i] = true;
                }
            }
        }
    }

    public void DFS_recur(int v, boolean [] visited){
        visited[v] = true;
        System.out.print(v + " ");
    
        for (int i = 0; i < NUMBER_OF_VERTICES; i++){
            if(adj[v][i] != 0 && visited[i] == false){
                DFS_recur(i, visited);
            }
        } 
    }

    public void DFS_recur(int v){
        boolean visited[] = new boolean[NUMBER_OF_VERTICES];
        System.out.println("DFS recur: ");
        DFS_recur(v, visited);
        System.out.println();
    }

    /////////////////////////////////////////////////////
    /// Excercise 1
    public int countVertices(){
        return NUMBER_OF_VERTICES;
    }

    public int countEdges(){
        int count = 0; 
        for (int i = 0; i < NUMBER_OF_VERTICES; i++){
            for(int j = i; j < NUMBER_OF_VERTICES; j++){
                if(adj[i][j] != 0){
                    count++;
                }
            }
        }
       return count;
    }

    public ArrayList<Integer> neighborVertex(int u){
        ArrayList <Integer> a = new ArrayList<>();
        for(int i = 0; i < NUMBER_OF_VERTICES; i++){
            if(adj[u][i] != 0){
                a.add(i);
            }
        }
        return a;
    }

    public boolean checkExistence(int u, int v){
        return adj[u][v] != 0 ? true : false;
    }

    /// Excercise 4
    public AdjacencyList convertToAL(){
        AdjacencyList a = new AdjacencyList(NUMBER_OF_VERTICES);
        for (int i = 0; i < NUMBER_OF_VERTICES; i++){
            for(int j = i; j < NUMBER_OF_VERTICES; j++){
                if(adj[i][j] != 0){
                    a.addEdge(i, j);
                    a.addEdge(j, i);
                }
            }
        }
        return a;
    }
    /// Excercise 5c 
    public void DFS_stack(int v){
        boolean visited[] = new boolean[NUMBER_OF_VERTICES];
        Stack<Integer> stack = new Stack<>();

        visited[v] = true;
        stack.push(v);

        while(!stack.isEmpty()){
            int curr = stack.pop();
            System.out.print(curr + " ");

            for(int i = 0; i < NUMBER_OF_VERTICES; i++){
                if(adj[curr][i] != 0 && visited[i] == false){
                    visited[i] = true;
                    stack.push(i);
                }
            }
        }
    }
    /// Excercise 5d
    public boolean isReachable(int u, int v){
        boolean visited[] = new boolean[NUMBER_OF_VERTICES];
        return isReachable(u, v, visited);
    }

    public boolean isReachable(int u, int v, boolean[] visited){
        if(u== v){
            return true;
        }

        visited[u] = true;

        for(int i = 0; i < NUMBER_OF_VERTICES; i++){
            if(adj[u][i] != 0 && visited[i]== false){
                if(isReachable(i, v, visited));
                return true;
            }
        }
        return false;
    }
}