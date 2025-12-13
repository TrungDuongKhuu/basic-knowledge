public class IDCard {
      // code here
      private int soDinhDanh;
      private String hoTen;
      private String gioiTinh;
      private String ngaySinh;
      private String diaChi;
      private int sdt;
      // Phương thuc 
      public IDCard (int soDinhDanh, String hoTen,String gioiTinh, String ngaySinh, String diaChi, int sdt){
            this.soDinhDanh = soDinhDanh;
            this.hoTen = hoTen;
            this.gioiTinh = gioiTinh;
            this.ngaySinh = ngaySinh;
            this.diaChi = diaChi;
            this.sdt = sdt;
      }

      public int getSoDinhDanh(){
            return soDinhDanh;
      }
      public void setSoDinhDanh(int soDinhDanh){
            this.soDinhDanh = soDinhDanh;
      }

      public String getHoTen(){
            return hoTen;
      }
      public void setHoTen(String hoTen){
            this.hoTen = hoTen;
      }


      public String getGioiTinh(){
            return gioiTinh;
      }
      public void setGioiTinh(String gioiTinh){
            this.gioiTinh = gioiTinh;
      }


      public String getNgaySinh(){
            return ngaySinh;
      }
      public void setNgaySinh(String ngaySinh){
            this.ngaySinh = ngaySinh;
      }


      public String getDiaChi(){
            return diaChi;
      }
      public void setDiaChi(String diaChi){
            this.diaChi = diaChi;
      }


      public int getSDT(){
            return sdt;
      }
      public void setSDT(int sdt){
            this.sdt = sdt;
      }         

      // them phuong thuc lay nam
      public int getNamSinh(){
            String[] temp = getNgaySinh().split("/");
            int namSinh = Integer.parseInt(temp[2]);
            return namSinh;
      }

      public String toString(){
            return soDinhDanh+","+hoTen+ ","+gioiTinh+ "," +ngaySinh+ "," +diaChi+ "," +sdt;
      }
}
