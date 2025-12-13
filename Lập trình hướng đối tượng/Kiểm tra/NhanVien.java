public abstract class NhanVien{
    protected String MaNV;
    protected String tenNV;
    protected double heSoLuong;
    protected int luongCoBan;

    public NhanVien (String MaNV, String tenNV, double heSoLuong, int luongCoBan){
        this.MaNV = MaNV;
        this.tenNV = tenNV;
        this.heSoLuong = heSoLuong;
        this.luongCoBan = luongCoBan;
    }

    public int luongCoDinh (int soNgayNghi){
        double s;
        if(soNgayNghi == 0){
            s = luongCoBan* heSoLuong+ 500000;
            return (int) s;
        }
        else{
            s = luongCoBan* heSoLuong;
            return (int) s;
        }
    }

    public abstract int tienThuongThem();

    public int tinhTongLuong(int soNgayNghi){
        return luongCoDinh(soNgayNghi) + tienThuongThem();
    }
    
}