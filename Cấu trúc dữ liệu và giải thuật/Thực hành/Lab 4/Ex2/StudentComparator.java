import java.util.Comparator;
public class StudentComparator implements Comparator <Student>{
    private boolean ascending;


    public StudentComparator(boolean ascending) {
        this.ascending = ascending;
    }


    @Override
    public int compare(Student s1, Student s2) {
        double avg1 = s1.getAvg();
        double avg2 = s2.getAvg();

        int result = Double.compare(avg1, avg2);

        return ascending ? result : -result;
    }


}
