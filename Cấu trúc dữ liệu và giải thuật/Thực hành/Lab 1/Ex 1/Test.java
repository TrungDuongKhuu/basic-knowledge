public class Test {
    public static void main(String[] args) {
            // Tạo một danh sách liên kết và thêm các phần tử vào đó
        LinkedList linkedList = new LinkedList();
    
        Fraction f1 = new Fraction(1, 2);
        Fraction f2 = new Fraction(3, 4);
        Fraction f3 = new Fraction(2, 5);
        Fraction f4 = new Fraction(2, 4);

        linkedList.add(f1);
        linkedList.add(f2);
        linkedList.add(f3);
        linkedList.add(f4);

        linkedList.print();

        boolean areEqual1 = f1.equals(f4); 
        boolean areEqual2 = f1.equals(new Fraction(2, 4));

        System.out.println("Are f1 and f2 equal ? " + areEqual1);
        System.out.println("Are f1 and another f equal ? " + areEqual2);
    }

    }
    

