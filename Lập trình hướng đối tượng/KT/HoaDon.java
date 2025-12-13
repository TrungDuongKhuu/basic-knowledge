import java.util.ArrayList;
import java.io.*;
import java.util.Scanner;

public class HoaDon {
    private ArrayList<SanPham> dsSanPham;

    public HoaDon(String path) {
        docDSSanPham(path);
    }

    public void docDSSanPham(String path) {
        dsSanPham = new ArrayList<>();
        try {
            Scanner sp = new Scanner(new FileReader(path));
            while (sp.hasNextLine()) {
                String data = sp.nextLine();
                String[] dataArr = data.split(",");
                String maSanPham = dataArr[0];
                String tenSanPham = dataArr[1];
                String donViTinh = dataArr[2];
                double giaTien = Double.valueOf(dataArr[3]);
                int soLuong = Integer.valueOf(dataArr[4]);
                if (maSanPham.charAt(0) == 'T')
                    dsSanPham.add(new TraiCay(maSanPham, tenSanPham, donViTinh, giaTien,soLuong));
                else if (maSanPham.charAt(0) == 'B')
                    dsSanPham.add(new BanhMut(maSanPham, tenSanPham, donViTinh, giaTien, soLuong));
            }
            sp.close();
        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    public String layDonViTinh(String maSP) {
        if (maSP.charAt(0) == 'T') {
            return "kg";
        } else if (maSP.charAt(0) == 'B') {
            return "hop";
        } else {
            return "";
        }
    }

    public double thanhTien() {
        double tong = 0;
        for (SanPham sp : dsSanPham) {
            tong += sp.thanhTien();
        }
        return tong;
    }

    public double tinhThue() {
        return thanhTien() * 0.05;
    }

    public double tinhTongGiaTriHoaDon() {
        return thanhTien() + tinhThue();
    }

    public void inThongTinSanPham() {
        for (SanPham sp : dsSanPham) {
            System.out.println(sp.toString());
        }
    }
}