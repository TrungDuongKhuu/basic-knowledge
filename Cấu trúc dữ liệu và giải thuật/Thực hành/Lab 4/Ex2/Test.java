import java.util.Arrays;
public class Test {
    public static void print(Student[] arr){
        for (Student s : arr) {
            if (s != null) {
                System.out.println(s + "\t");
            }
        }
    }

    public static void main(String[] args){
        Student[] students = new Student[5];

        students[0] = new Student("Duong", 10, 9, 10);
        students[1] = new Student("Hao", 7, 8, 9);
        students[2] = new Student("Hung", 4, 5, 6);
        students[3] = new Student("Hai", 1, 2, 3);
        students[4] = new Student("Hong", 4, 6, 9);
        System.out.println("Before: ");
        print(students);

        Arrays.sort(students, new StudentComparator(true));

        System.out.println("After sort in ASC: ");
        print(students);

        Arrays.sort(students, new StudentComparator(false));

        System.out.println("After sort in DESC: ");
        print(students);
    }
}
