public class NhanVienKinhDoanh extends NhanVien {
    private String linhVucHoatDong;
    private int  tongSoHopDong;

    public NhanVienKinhDoanh(String maNV, String tenNV, double heSoLuong, int luongCoBan, String linhVucHoatDong, int tongSoHopDong){
        super(maNV, tenNV, heSoLuong, luongCoBan);
        this.linhVucHoatDong = linhVucHoatDong;
        this.tongSoHopDong = tongSoHopDong;
    }

    public int tinhTongLuong(int soNgayNghi){
        if(tongSoHopDong >= 30){
            return super.tinhTongLuong(soNgayNghi)+ tongSoHopDong*300000;
        }else
        return super.tinhTongLuong(soNgayNghi);
    }

    public int tienThuongThem(){
        if(linhVucHoatDong.equals("Bat Dong San") || linhVucHoatDong.equals("Bao Hiem")){
            return 2000000;
        }
        else return 1000000;
    }
}