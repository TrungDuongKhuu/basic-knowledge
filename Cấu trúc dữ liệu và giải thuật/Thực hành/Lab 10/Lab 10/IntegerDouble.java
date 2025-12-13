public class IntegerDouble {

    private Integer source;
    private Integer dest;

    public IntegerDouble( Integer s, Integer d){
        source = s;
        dest = d;
    }

    public Integer getSource(){
        return source;
    }
    public Integer getDest(){
        return dest;
    }

    @Override 
    public String toString(){
        return source + " "+ dest;
    }
}
