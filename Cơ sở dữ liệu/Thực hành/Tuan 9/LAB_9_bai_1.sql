CREATE DATABASE QLS
GO
USE QLS
GO
-- Tạo bảng NhomSach
CREATE TABLE NhomSach (
    MaNhom CHAR(5) PRIMARY KEY,
    TenNhom NVARCHAR(25)
);

-- Tạo bảng NhanVien
CREATE TABLE NhanVien (
    MaNV CHAR(5) PRIMARY KEY,
    HoLot NVARCHAR(25),
    TenNV NVARCHAR(10),
    Phai NVARCHAR(3),
    NgaySinh SMALLDATETIME,
    DiaChi NVARCHAR(40)
);

-- Tạo bảng DanhMucSach
CREATE TABLE DanhMucSach (
    MaSach CHAR(5) PRIMARY KEY,
    TenSach NVARCHAR(40),
    TacGia NVARCHAR(20),
    MaNhom CHAR(5),
    DonGia NUMERIC(5),
    SLTon NUMERIC(5),
    FOREIGN KEY (MaNhom) REFERENCES NhomSach(MaNhom)
);

-- Tạo bảng HoaDon
CREATE TABLE HoaDon (
    MaHD CHAR(5) PRIMARY KEY,
    NgayBan SMALLDATETIME,
    MaNV CHAR(5),
    FOREIGN KEY (MaNV) REFERENCES NhanVien(MaNV)
);

-- Tạo bảng ChiTietHoaDon
CREATE TABLE ChiTietHoaDon (
    MaHD CHAR(5),
    MaSach CHAR(5),
    SoLuong NUMERIC(5),
    PRIMARY KEY (MaHD, MaSach),
    FOREIGN KEY (MaHD) REFERENCES HoaDon(MaHD),
    FOREIGN KEY (MaSach) REFERENCES DanhMucSach(MaSach)
);
--1. Viết trigger cho thao tác Insert của bảng NHOMSACH. Khi có thao tác chèn vào
--bảng nhóm sách thì đưa ra một thông báo là ‘Có <n> mẫu tin được chèn’.
USE QLS
GO
CREATE TRIGGER CAU_1 
ON NhomSach 
AFTER INSERT 
AS
BEGIN 
	DECLARE @NumInserted INT

	SELECT	@NumInserted = COUNT(*) FROM INSERTED

	IF @NumInserted > 0
    BEGIN
        PRINT N'Có ' + CAST(@NumInserted AS NVARCHAR) + N' mẫu tin được chèn.';
    END
END
GO
--2. Viết trigger cho thao tác Insert trên bảng HOADON. Sau khi có mẫu tin được chèn
--vào bảng HOADON thì mẫu tin đó cũng được chèn vào bảng HOADON_Luu.
--Lưu ý: nếu chưa có bảng HOADON_Luu thì tạo HOADON_Luu (có cấu trúc
--hoàn toàn giống như bảng HOADON) trước khi kiểm chứng trigger.
USE QLS
GO
CREATE TRIGGER CAU_2
ON HoaDon
AFTER INSERT 
AS
BEGIN 
	IF OBJECT_ID('HOADON_Luu') IS NULL
	BEGIN
		CREATE TABLE HOADON_Luu(
		    MaHD CHAR(5),
            NgayBan SMALLDATETIME,
            MaNV CHAR(5)
			)
	END;

	INSERT INTO HOADON_Luu (MaHD, NgayBan, MaNV)
    SELECT MaHD, NgayBan, MaNV FROM INSERTED
END
GO
--3. Viết trigger cho thao tác Insert, Update, Delete trên bảng CHITIETHOADON. Khi
--có mẫu tin được chèn vào hoặc hiệu chỉnh hoặc xoá thì cập nhật lại cột
--TongTriGia trong bảng HOADON với TongTriGia = Tổng tiền của Số lượng *
--Đơn giá.
--Lưu ý: nếu bảng HOADON chưa có cột TongTriGia thì bổ sung vào trước khi
--kiểm chứng trigger.
USE QLS
GO
ALTER TABLE HoaDon ADD TongTriGia FLOAT
USE QLS
GO
CREATE TRIGGER CAU_3
ON ChiTietHoaDon
AFTER INSERT, UPDATE, DELETE 
AS
BEGIN
	UPDATE HoaDon
	SET TongTriGia = (
		SELECT SUM( CTHD.SoLuong * DMS.DonGia)
		FROM ChiTietHoaDon CTHD, DanhMucSach DMS, HoaDon HD
		WHERE CTHD.MaSach = DMS.MaSach AND CTHD.MaHD = HD.MaHD
	)
	FROM HoaDon
    WHERE EXISTS (
        SELECT 1
        FROM INSERTED AS I
        WHERE I.MaHD = HoaDon.MaHD
    ) OR EXISTS (
        SELECT 1
        FROM DELETED AS D
        WHERE D.MaHD = HoaDon.MaHD
    )
END
GO
--4. Viết trigger cho thao tác Insert, Update để kiểm tra ràng buộc liên thuộc tính liên
--quan hệ giữa GIABAN trong CHITIETHOADON và DONGIA trong bảng mặt
--hàng như sau: GIABAN trong CHITIETHOADON luôn luôn bằng DONGIA
--trong DANHMUCSACH, nếu vi phạm thì thông báo và không cho phép Insert hay
--Update.
USE QLS
GO
ALTER TABLE ChiTietHoaDon ADD GiaBan NUMERIC(5) 
USE QLS
GO
CREATE TRIGGER CAU_4
ON ChiTietHoaDon
AFTER INSERT, UPDATE
AS
BEGIN 
    IF EXISTS (
        SELECT 1
        FROM INSERTED AS I
        INNER JOIN DanhMucSach ON I.MaSach = DanhMucSach.MaSach
        WHERE I.GiaBan <> DanhMucSach.DonGia
    )
    BEGIN
        PRINT N'Ràng buộc GIABAN - DONGIA không được thỏa mãn. Thao tác INSERT hoặc UPDATE không được phép';
		ROLLBACK TRANSACTION
		RETURN 
	END
END
GO
--5. Có ràng buộc liên thuộc tính là ngày bán của một HOADON thì luôn luôn lớn hơn
--hay bằng ngày lập hóa đơn . Hãy bắt ràng buộc trên khi cần thiết.
USE QLS
GO
ALTER TABLE HoaDon ADD NgayLapHoaDon SMALLDATETIME 
USE QLS
GO
CREATE TRIGGER CAU_5
ON HoaDon
AFTER INSERT, UPDATE
AS
BEGIN
    IF EXISTS (
        SELECT 1
        FROM INSERTED AS I
        JOIN HoaDon H ON I.MaHD = H.MaHD
        WHERE I.NgayBan < H.NgayLapHoaDon
    )
    BEGIN
        PRINT N'Ngày bán phải lớn hơn hoặc bằng ngày lập hóa đơn.'
        ROLLBACK TRANSACTION;
        RETURN
    END
END
GO

