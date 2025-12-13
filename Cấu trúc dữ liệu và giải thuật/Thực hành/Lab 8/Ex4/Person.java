public class Person {
    String name;
    int priority;

    public Person(String name, int i){
        this.name = name;
        this.priority = i;
    }

    public Person(){
        this.name = "";
        this.priority = 0;
    }
    public boolean equals(Person otherPerson) {
        return this.priority == otherPerson.priority;
    }

    public String toString() {
        return "Person{name='" + name + "', priority=" + priority + '}';
    }
}
