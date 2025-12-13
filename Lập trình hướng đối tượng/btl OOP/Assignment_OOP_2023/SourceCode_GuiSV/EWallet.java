public class EWallet implements Payment, Transfer {
	// code here
	private int sdt;
	private double soDuTaiKhoan;

	public EWallet (int sdt){
		this.sdt = sdt;
		this.soDuTaiKhoan = 0.0;
	}
	//overide interface

	//overide Payment
	public boolean pay(double amount){
		if(amount <= this.soDuTaiKhoan){
			this.soDuTaiKhoan-= amount; 
			return true;
		}else
			return false;
	}
	public double checkBalance(){
		return this.soDuTaiKhoan;
	}

	//overide Transfer
	public boolean transfer (double amount, Transfer to){
		if(amount + transferFee * amount <= soDuTaiKhoan && to instanceof EWallet){
			EWallet eWallet = (EWallet) to;
			soDuTaiKhoan -= (amount + transferFee * amount);
			eWallet.topUp(amount);
			return true;
		}if(amount + transferFee * amount <= soDuTaiKhoan && to instanceof BankAccount){
			BankAccount bankAccount = (BankAccount) to;
			soDuTaiKhoan -= (amount + transferFee * amount);
			bankAccount.topUp(amount);
			return true;
		}else return false;
	}

	// phuong thuc naptien 
	public void topUp(double tienNap){
		this.soDuTaiKhoan += tienNap;
	}

	public int getSDT(){
		return this.sdt;
	}

	public void setSDT(int sdt){
		this.sdt= sdt;
	}


	public String toString(){
		return this.sdt+ ","+this.checkBalance();
	}
	
}
