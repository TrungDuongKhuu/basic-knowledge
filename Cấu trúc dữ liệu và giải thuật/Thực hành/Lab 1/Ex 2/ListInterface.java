import java.util.NoSuchElementException;

interface ListInterface <E> {
    E removeCurr(Node <E> curr) throws NoSuchElementException;
}
