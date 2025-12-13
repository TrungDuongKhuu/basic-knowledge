--4. Bài tập tự làm
--Viết các hàm sau:
--a. Lấy ra họ, tên, họ lót (nếu có)
-- Hàm lấy ra họ của sinh viên
CREATE FUNCTION CAUA_HO (@masv VARCHAR(10))
RETURNS NVARCHAR(50)
AS
BEGIN
    DECLARE @ho NVARCHAR(50);
    
    SELECT @ho = CASE WHEN CHARINDEX(' ', hoten) > 0 THEN LEFT(hoten, CHARINDEX(' ', hoten) - 1) ELSE hoten END
    FROM Sinhvien
    WHERE masv = @masv
    
    RETURN @ho
END

-- Hàm lấy ra tên của sinh viên
CREATE FUNCTION CAUA_TEN (@masv VARCHAR(10))
RETURNS NVARCHAR(50)
AS
BEGIN
    DECLARE @ten NVARCHAR(50)
    
    SELECT @ten = CASE WHEN CHARINDEX(' ', hoten) > 0 THEN RIGHT(hoten, LEN(hoten) - CHARINDEX(' ', hoten)) ELSE hoten END
    FROM Sinhvien
    WHERE masv = @masv
    
    RETURN @ten
END

-- Hàm lấy ra họ lót (nếu có) của sinh viên
CREATE FUNCTION CAUA_HOLOT (@masv VARCHAR(10))
RETURNS NVARCHAR(50)
AS
BEGIN
    DECLARE @holot NVARCHAR(50)
    
    SELECT @holot = CASE WHEN CHARINDEX(' ', hoten) > 0 THEN SUBSTRING(hoten, CHARINDEX(' ', hoten) + 1, LEN(hoten) - CHARINDEX(' ', hoten) - CHARINDEX(' ', REVERSE(hoten))) ELSE '' END
    FROM Sinhvien
    WHERE masv = @masv
    
    RETURN @holot
END
--b. Hiển thị họ tên, ngày sinh, thứ (trong tuần, tiếng Việt) mà sinh viên được sinh ra
CREATE FUNCTION THU_TVIET (@NGAY DATE)
RETURNS NVARCHAR(20) 
AS BEGIN 
    DECLARE @thu NVARCHAR(20)
    DECLARE @thu_en VARCHAR(20)

    SET @thu_en = DATENAME(WEEKDAY, @NGAY)

    SET @thu = CASE
        WHEN @thu_en = 'Monday' THEN N'Thứ hai'
        WHEN @thu_en = 'Tuesday' THEN N'Thứ ba'
        WHEN @thu_en = 'Wednesday' THEN N'Thứ tư'
        WHEN @thu_en = 'Thursday' THEN N'Thứ năm'
        WHEN @thu_en = 'Friday' THEN N'Thứ sáu'
        WHEN @thu_en = 'Saturday' THEN N'Thứ bảy'
        WHEN @thu_en = 'Sunday' THEN N'Chủ nhật'
        ELSE N'Không rõ'
    END

    RETURN @thu
END

CREATE FUNCTION CAU_B()
RETURNS TABLE
AS
RETURN (
    SELECT hoten, ngaysinh, dbo.THU_TVIET(ngaysinh) AS Thu
    FROM sinhvien
);
--c. Tạo bảng dữ liệu chứa các sinh viên có điểm trung bình < 5. Thông tin gồm: mã sv, họ tên,
--năm sinh, điểm trung bình (1 số thập phân)
CREATE FUNCTION CAU_C()
RETURNS TABLE 
AS
RETURN (
	SELECT sv.masv, sv.hoten, sv.ngaysinh, AVG(kq.diem) AS diemtrungbinh
	FROM Sinhvien sv, Ketqua kq
	WHERE sv.masv = kq.masv
	GROUP BY sv.masv, sv.hoten, sv.ngaysinh
	HAVING AVG(kq.diem) < 5
);
--d. Hiện thị mã lớp, tên lớp từ mã sinh viên.
CREATE FUNCTION CAU_D(@masv VARCHAR(10))
RETURNS TABLE
AS
RETURN (
	SELECT l.malop, l.tenlop
	FROM Sinhvien sv, Lop l 
	WHERE @masv = sv.masv AND l.malop = sv.malop
);
--e. Hiển thị điểm trung bình của một môn học
CREATE FUNCTION CAU_E (@mamh VARCHAR(10))
RETURNS TABLE
AS
RETURN (
	SELECT mh.mamh, mh.tenmh, AVG(kq.diem)
	FROM Monhoc mh, Ketqua kq 
	WHERE @mamh = mh.mamh AND mh.mamh = kq.mamh
	GROUP BY mh.mamh, mh.tenmh
);
--f. Cho biết điểm trung bình cao nhất của sinh viên khi biết mã lớp.
CREATE FUNCTION CAU_F (@malop VARCHAR(10))
RETURNS FLOAT
AS
BEGIN
    DECLARE @diemcao FLOAT;

    SELECT TOP 1 @diemcao = AVG(diem)
    FROM Ketqua kq, Sinhvien sv
    WHERE sv.malop = @malop AND kq.masv = sv.masv
    GROUP BY sv.masv
    ORDER BY AVG(diem) DESC;

    RETURN @diemcao;
END;
--g. Tạo mã lớp tự động theo nguyên tắc: mã lớp = “mã khoa” + <số thứ tự> (2 chữ số). Ví dụ: lớp
--thuộc khoa tin học mới nhất là TH10 thì lớp tiếp theo sẽ là TH11. Hàm nhận vào 1 tham số là
--mã khoa và trả về mã lớp thuộc khoa đó.
CREATE FUNCTION CAU_G(@makhoa VARCHAR(10))
RETURNS VARCHAR(10)
AS
BEGIN
    DECLARE @mamax VARCHAR(10);

    SELECT @mamax = MAX(malop)
    FROM Lop
    WHERE LEFT(malop, LEN(@makhoa)) = @makhoa;

    IF @mamax IS NULL
    BEGIN
        SET @mamax = @makhoa + '00';
    END
    ELSE
    BEGIN
        SET @mamax = @makhoa + RIGHT('00' + CAST(CONVERT(INT, SUBSTRING(@mamax, LEN(@makhoa) + 1, LEN(@mamax))) + 1 AS VARCHAR(2)), 2);
    END

    RETURN @mamax;
END;
--5. Bài tập về nhà
--Cho CSDL quản lý NGK với các bảng
-- NSX (maNSX, ten NSX)
-- NGK (MaNGK, TenNGK, DVT, soluong, dongia, Maloai)
-- Hoadon (sohd, ngaylap)
-- CTHD (sohd, MaNGK, soluong, dongia)
--Yêu cầu: Viết các hàm sau:
--a. Phát sinh số hoá đơn mới, cho biết: số hoá đơn được tạo dựa vào ngày lập và số thứ tự. Ví dụ:
--số hoá đơn có mã là: 2303161 nghĩa là hoá đơn 1 ngày 23/03/16. Hoá đơn tiếp theo cùng ngày
--sẽ là: 2303162
CREATE FUNCTION CAU5_A (@ngaylap DATE)
RETURNS VARCHAR(10)
AS
BEGIN
    DECLARE @sotu VARCHAR(2);
    DECLARE @sodh VARCHAR(10);
    DECLARE @macth CHAR(6);

    SET @sotu = RIGHT('00' + CAST(DATEPART(DAY, @ngaylap) AS VARCHAR(2)), 2);
    SET @macth = RIGHT('00' + CAST(DATEPART(MONTH, @ngaylap) AS VARCHAR(2)), 2) + RIGHT(CAST(DATEPART(YEAR, @ngaylap) AS VARCHAR(4)), 2);

    SELECT TOP 1 @sodh = RIGHT(sohd, 5)
    FROM Hoadon
    WHERE LEFT(sohd, 6) = @macth
    ORDER BY sohd DESC;

    IF @sodh IS NULL
    BEGIN
        SET @sodh = '00001';
    END
    ELSE
    BEGIN
        SET @sodh = RIGHT('00000' + CAST(CAST(@sodh AS INT) + 1 AS VARCHAR(5)), 5);
    END

    RETURN @macth + @sotu + @sodh;
END;

--b. Thêm một hoá đơn mới, với Số hoá đơn như câu a, ngày lập là ngày hiện hành
CREATE FUNCTION CAU5_B()
RETURNS TABLE
AS
RETURN (
    DECLARE @sohd VARCHAR(10);
    SET @sohd = dbo.CAU5_A(GETDATE());

    INSERT INTO Hoadon (sohd, ngaylap)
    VALUES (@sohd, GETDATE());

    SELECT @sohd AS sohd, GETDATE() AS ngaylap;
);
--c. Thêm 1 NGK mới, Mã NGK tự phát sinh theo nguyên tắc: mã NSX + “số thứ tự” (gồm 3 chữ
--số”. Ví dụ mã loại “COCA”, số thứ tự hiện hành là 10 thì NGK Coca tiếp theo là: COCA011.
CREATE FUNCTION CAU5_C(@maNSX VARCHAR(10), @tenNGK NVARCHAR(50), @dvt NVARCHAR(10), @soluong INT, @dongia FLOAT, @maloai VARCHAR(10))
RETURNS TABLE
AS
RETURN (
    DECLARE @manguyenlieu VARCHAR(13);
    DECLARE @sotu INT;

    SET @sotu = ISNULL((SELECT MAX(CAST(RIGHT(MaNGK, 3) AS INT)) FROM NGK WHERE LEFT(MaNGK, LEN(@maNSX)) = @maNSX), 0) + 1;
    
    SET @manguyenlieu = @maNSX + RIGHT('000' + CAST(@sotu AS VARCHAR(3)), 3);

    INSERT INTO NGK (MaNGK, TenNGK, DVT, soluong, dongia, Maloai)
    VALUES (@manguyenlieu, @tenNGK, @dvt, @soluong, @dongia, @maloai);

    SELECT * FROM NGK WHERE MaNGK = @manguyenlieu;
);

--d. Thêm một CTHD, lưu ý: số lượng phải <= số lượng trên bảng NGK, đơn giá = đơn giá NGK
--* 1.5
CREATE FUNCTION CAU5_D(@sohd VARCHAR(10), @maNGK VARCHAR(10), @soluong INT)
RETURNS TABLE
AS
RETURN (
    DECLARE @dongia FLOAT;
    DECLARE @soluong_ngk INT;

    SELECT @dongia = dongia, @soluong_ngk = soluong FROM NGK WHERE MaNGK = @maNGK;

    IF @dongia IS NOT NULL AND @soluong_ngk IS NOT NULL AND @soluong <= @soluong_ngk
    BEGIN
        INSERT INTO CTHD (sohd, MaNGK, soluong, dongia)
        VALUES (@sohd, @maNGK, @soluong, @dongia * 1.5);

        SELECT * FROM CTHD WHERE sohd = @sohd AND MaNGK = @maNGK;
    END
    ELSE
    BEGIN
        SELECT NULL AS sohd, NULL AS MaNGK, NULL AS soluong, NULL AS dongia;
    END;
);

--e. Cho biết tổng tiền của một hoá đơn nào đó
CREATE FUNCTION CAU5_E(@sohd VARCHAR(10))
RETURNS FLOAT
AS
BEGIN
    DECLARE @tongtien FLOAT;

    SELECT @tongtien = SUM(cthd.soluong * cthd.dongia)
    FROM CTHD
    WHERE cthd.sohd = @sohd;

    RETURN @tongtien;
END;
--f. Cho biết các NGK được bán vào tháng 3 năm 2016.
CREATE FUNCTION CAU5_F()
RETURNS TABLE
AS
RETURN (
    SELECT ngk.MaNGK, ngk.TenNGK, ngk.DVT, ngk.soluong, ngk.dongia, ngk.Maloai
    FROM NGK ngk, CTHD cthd, Hoadon hd
    WHERE MONTH(hd.ngaylap) = 3 AND YEAR(hd.ngaylap) = 2016 AND ngk.MaNGK = cthd.MaNGK AND cthd.sohd = hd.sohd
);
