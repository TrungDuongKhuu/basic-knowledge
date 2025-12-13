public class Test_Ex1 {
    public static void main(String[] args) {
        // Create a Stack of Fractions
        MyStack<Fraction> fractionStack = new MyStack<>();
        Fraction fraction1 = new Fraction(1, 2);
        Fraction fraction2 = new Fraction(4, 8);

        fractionStack.push(fraction1);
        fractionStack.push(fraction2);

        System.out.println("Stack Top: " + fractionStack.getPeek());
        System.out.println(fraction1.equals(fraction2));
        // Create a Queue of Fractions
        MyQueue<Fraction> fractionQueue = new MyQueue<>();
        Fraction fraction3 = new Fraction(5, 6);
        Fraction fraction4 = new Fraction(7, 8);

        fractionQueue.enQueue(fraction3);
        fractionQueue.enQueue(fraction4);

        System.out.println("Queue Front: " + fractionQueue.getFront());
    }    
}
