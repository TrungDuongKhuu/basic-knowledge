public class ConvenientCard implements Payment{
	// code here
    private String type;
	private IDCard theDinhDanh;
	private double soDuTaiKhoan;

	public ConvenientCard(IDCard theDinhDanh) throws CannotCreateCard{
		if(2023 - theDinhDanh.getNamSinh() < 12){
			throw new CannotCreateCard("Not enough age");
		}else if (2023 - theDinhDanh.getNamSinh() <= 18){
			this.type = "Student";
			this.theDinhDanh = theDinhDanh;
			this.soDuTaiKhoan = 100;
		}else {
			this.type = "Adult";
			this.theDinhDanh = theDinhDanh;
			this.soDuTaiKhoan = 100;
		}
	}

	// overide interface 
	public boolean pay(double amount){
		if(this.type.equals("Student") && amount <= this.soDuTaiKhoan){
			this.soDuTaiKhoan -= amount; 
			return true;
		}else{
			double total = amount*1.0 + 0.01*amount;
			if (this.type.equals("Adult") && total <= this.soDuTaiKhoan){
				this.soDuTaiKhoan -= total;
				return true;
			} 	
		}
		return false;
		
	}
    public double checkBalance(){
		return this.soDuTaiKhoan;
	}
	
	public IDCard getIdCard(){
		return this.theDinhDanh;
	}

	public String getType() {
		return this.type;
	}

	public void topUp (double tienNap){
		this.soDuTaiKhoan += tienNap;
	}

	public String toString(){
		return theDinhDanh.toString()+","+getType()+","+this.soDuTaiKhoan;
	}
}
