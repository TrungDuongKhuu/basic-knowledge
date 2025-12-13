public class BankAccount implements Payment, Transfer{
    // code here
    private int soTK;
    private double laiSuat;
    private double soDuTaiKhoan;

    public BankAccount(int soTK, double laiSuat){
        this.soTK = soTK;
        this.laiSuat = laiSuat;
        this.soDuTaiKhoan = 50;
    }
	//overide Payment
	@Override
	public boolean pay(double amount){
		if(amount + 50 <= this.soDuTaiKhoan){
			this.soDuTaiKhoan -= amount; 
			return true;
		} else {
			return false;
		}
	}
	public double checkBalance(){
		return this.soDuTaiKhoan;
	}

	//overide Transfer
	public boolean transfer (double amount, Transfer to){
		if(amount + transferFee * amount + 50 <= soDuTaiKhoan && to instanceof BankAccount){
			BankAccount bankAccount = (BankAccount) to;
			soDuTaiKhoan -= amount + transferFee * amount;
			bankAccount.topUp(amount);
			return true;
		}else if(amount + transferFee * amount + 50 <= soDuTaiKhoan && to instanceof EWallet){
			EWallet eWallet = (EWallet) to;
			soDuTaiKhoan -= amount + transferFee * amount;
			eWallet.topUp(amount);
			return true;	
		}else return false;
	}
	// phuong thuc naptien 

	public void topUp (double tienNap){
		this.soDuTaiKhoan += tienNap;
	}

	public int getSTK(){
		return this.soTK;
	}
	public void setSTK(int soTK){
		this.soTK = soTK;
	}

    public String toString(){
		return this.soTK+ ","+this.laiSuat+ ","+this.soDuTaiKhoan;
	}
	
}
