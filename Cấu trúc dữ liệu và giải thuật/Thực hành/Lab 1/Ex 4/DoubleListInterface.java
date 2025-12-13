import java.util.NoSuchElementException;
interface DoubleListInterface {
    public void add (double item);
    public double remove (double item) throws NoSuchElementException;
    public boolean find (double item)throws NoSuchElementException;
}