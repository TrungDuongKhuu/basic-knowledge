class Fraction {
    private int numerator;
    private int denominator;

    public Fraction() {
        numerator = 0;
        denominator = 1;
    }

    public Fraction (int x, int y){
        this.numerator = x;
        if ( y != 0){
            this.denominator = y;
        } else{
            throw new IllegalArgumentException("Denominator cannot be zero.");
        }
    }
    public Fraction (Fraction f){
        this.numerator = f.numerator;
        this.denominator = f.denominator;
    }

    public String toString(){
        return this.numerator+ "/" +this.denominator;
    }

    public boolean equals(Object f){
        if(this == f){
            return true;
        }

        if(f == null || getClass() != f.getClass()){
            return false;
        }

        Fraction temp = (Fraction) f;
        int gcd = GCD(this.numerator, temp.denominator);
        int thisNum = this.numerator *(temp.denominator/gcd);
        int fNum = temp.numerator *(this.denominator/gcd);

        if(thisNum == fNum){
            return true;
        }
        else return false;
    }

    public int GCD (int a, int b){
    if(b == 0){
        return a; 
    }
    return GCD(b, a%b);
    }
}