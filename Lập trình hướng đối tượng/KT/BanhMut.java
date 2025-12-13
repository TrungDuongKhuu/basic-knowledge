public class BanhMut extends SanPham {
    private double soLuong;

    public BanhMut(String maSanPham, String tenSanPham, String donViTinh, double giaTien, double soLuong) {
        super(maSanPham, tenSanPham, donViTinh, giaTien);
        this.soLuong = soLuong;
    }

    public double getSoLuong() {
        return soLuong;
    }

    public void setSoLuong(double soLuong) {
        this.soLuong = soLuong;
    }

    public double thanhTien() {
        return this.soLuong * this.giaTien;
    }

    public double tinhThue() {
        return this.thanhTien() * 0.1;
    }
    @Override
    public String toString() {
        return super.toString() + " thanh tien: " +  (this.thanhTien() - this.tinhThue());
    }
}