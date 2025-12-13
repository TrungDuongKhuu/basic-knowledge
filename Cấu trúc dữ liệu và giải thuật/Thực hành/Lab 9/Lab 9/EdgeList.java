import java.util.ArrayList;
import java.util.HashSet;
import java.util.Vector;
import java.util.Set;

public class EdgeList {
    private Vector <IntegerTriple> edges;

    public EdgeList(){
        edges = new Vector<IntegerTriple>();
    }

    public void addEdge(int w, int u, int v){
        edges.add(new IntegerTriple(w, u, v));
    }

    public void printGraph(){
        for(int i = 0; i < edges.size(); i++){
            System.out.println(edges.get(i));
        }
    }

    /////////////////////////////////////////////
    ////// Excersise 3

    public int countVertices(){
        Set<Integer> vertices  = new HashSet<>();

        for (IntegerTriple a: edges){
            vertices.add(a.getDest());
            vertices.add(a.getSource());
        }

        return vertices.size();
    }

    public int countEdges(){
        return edges.size();
    }

    public ArrayList<Integer> neighborVertex(int u){
        ArrayList <Integer> arr = new ArrayList<>();
        for (IntegerTriple a: edges){
            if(a.getSource().equals(u)){
                arr.add(a.getDest());
            }            
            if(a.getDest().equals(u)){
                arr.add(a.getSource());
            }
        }
        return arr;
    }

    public boolean checkExistence(int u, int v){
        for(IntegerTriple a: edges){
            if(a.getSource().equals(u) && a.getDest().equals(v)){
                return true;
            }
        }
        return false;
    }
}
