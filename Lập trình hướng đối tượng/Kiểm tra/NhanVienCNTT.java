public class NhanVienCNTT extends NhanVien{
    private String viTri;
    private int soNamKinhNghiem;
    public NhanVienCNTT(String maNV, String tenNV, double heSoLuong, int luongCoBan, String viTri, int soNamKinhNghiem){
        super(maNV, tenNV, heSoLuong, luongCoBan);
        this.viTri = viTri;
        this.soNamKinhNghiem = soNamKinhNghiem;
    }
    public int phuCapViTri(){
        if(viTri.equals("Nhan Vien Van Hanh")|| viTri.equals("Nhan Vien Quan Tri Mang")){
                return 3000000;
            }
            else return 0;
    }
    public int tienThuongThem(){
        if(soNamKinhNghiem>=3){
            return phuCapViTri() + phuCapViTri()*10/100;
        }
        else return 0;
    }
}