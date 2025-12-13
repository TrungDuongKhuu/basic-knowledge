public class Student {
    private String name;
    private double mathematics;
    private double programming;
    private double DSA1;

    public Student(){
        name = "";
        mathematics= 0.0;
        programming= 0.0;
        DSA1 = 0.0;
    }

    public Student(String name, double math, double program, double DSA1){
        this.name = name;
        this.mathematics = math;
        this.programming = program;
        this.DSA1 = DSA1;
    }

    public double getAvg(){
        return 1.0/3.0*(mathematics+programming+DSA1);
    }

    public String toString(){
        return "Student -> Name: "+this.name+" -- Math: " +this.mathematics+ " -- Program: " +this.programming+" -- DSA1: " + this.DSA1 +" => Average grade: "+this.getAvg(); 
    }
}
