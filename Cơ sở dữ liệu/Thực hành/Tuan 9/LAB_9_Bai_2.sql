CREATE DATABASE QLTV
GO
USE QLTV
GO
-- Tạo bảng DocGia
CREATE TABLE DocGia (
    ma_DocGia CHAR(5) PRIMARY KEY,
    ho NVARCHAR(25),
    tenlot NVARCHAR(25),
    ten NVARCHAR(10),
    ngaysinh DATE
);

-- Tạo bảng Nguoilon
CREATE TABLE Nguoilon (
    ma_DocGia CHAR(5) PRIMARY KEY,
    sonha NVARCHAR(10),
    duong NVARCHAR(50),
    quan NVARCHAR(50),
    dienthoai NVARCHAR(15),
    han_sd DATE,
    FOREIGN KEY (ma_DocGia) REFERENCES DocGia(ma_DocGia)
);

-- Tạo bảng Treem
CREATE TABLE Treem (
    ma_DocGia CHAR(5) PRIMARY KEY,
    ma_DocGia_nguoilon CHAR(5),
    FOREIGN KEY (ma_DocGia) REFERENCES DocGia(ma_DocGia),
    FOREIGN KEY (ma_DocGia_nguoilon) REFERENCES Nguoilon(ma_DocGia)
);

-- Tạo bảng Tuasach
CREATE TABLE Tuasach (
    ma_tuasach CHAR(5) PRIMARY KEY,
    tuasach NVARCHAR(50),
    tacgia NVARCHAR(50),
    tomtat NVARCHAR(255)
);

-- Tạo bảng Dausach
CREATE TABLE Dausach (
    isbn CHAR(10) PRIMARY KEY,
    ma_tuasach CHAR(5),
    ngonngu NVARCHAR(20),
    bia NVARCHAR(50),
    trangthai NVARCHAR(20),
    FOREIGN KEY (ma_tuasach) REFERENCES Tuasach(ma_tuasach)
);

-- Tạo bảng Cuonsach
CREATE TABLE Cuonsach (
    isbn CHAR(10),
    ma_cuonsach CHAR(10) PRIMARY KEY,
    tinhtrang NVARCHAR(20),
    FOREIGN KEY (isbn) REFERENCES Dausach(isbn)
);
--Tạo một số Trigger như sau trong CSDL Thư viện:
--1. tg_delMuon:
--Nội dung: Cập nhật tình trạng của cuốn sách là yes.
USE QLTV
GO
CREATE TRIGGER tg_delMuon
ON Cuonsach
AFTER DELETE
AS
BEGIN
    UPDATE Cuonsach
    SET tinhtrang = 'yes'
    WHERE isbn IN (SELECT isbn FROM DELETED);
END
GO
--2. tg_insMuon:
--Nội dung: Cập nhật tình trạng của cuốn sách là no.
USE QLTV
GO
CREATE TRIGGER tg_insMuon
ON Cuonsach
AFTER INSERT
AS
BEGIN
    UPDATE Cuonsach
    SET tinhtrang = 'no'
    WHERE isbn IN (SELECT isbn FROM INSERTED)
END
GO
--3. tg_updCuonSach:
--Nội dung: Khi thuộc tính tình trạng trên bảng cuốn sách được cập nhật thì trạng
--thái của đầu sách cũng được cập nhật theo. Cài đặt các thủ tục sau cho CSDL
--Quản lý thư viện.
USE QLTV
GO
CREATE TRIGGER tg_updCuonSach
ON Cuonsach
AFTER UPDATE 
AS 
BEGIN
	UPDATE Dausach
	SET trangthai = I.tinhtrang
	FROM Dausach DS, INSERTED I
	WHERE DS.isbn = I.isbn
END
GO
--4. tg_InfThongBao
--Nội dung: Viết trigger khi thêm mới, sửa tên tác giả, thêm/sửa một tựa sách thì in
--ra câu thông báo bằng Tiếng Việt ‘Đã thêm mới tựa sách’.
--Gợi ý :
--Kiểm tra trigger đã tạo bằng khối lệnh để dữ liệu không bị thay đổi :
--begin tran
--khối lệnh thêm,xóa,sửa
--rollback
USE QLTV
GO
CREATE TRIGGER tg_InfThongBao
ON Tuasach
AFTER UPDATE, INSERT
AS 
BEGIN
	IF (EXISTS (SELECT 1 FROM INSERTED) AND NOT EXISTS (SELECT 1 FROM DELETED))
    BEGIN
        PRINT N'Đã thêm mới tựa sách'
    END
END
GO
--5. tg_SưaSach
--Nội dung: Viết trigger khi sửa tên tác giả cho một (hoặc nhiều) tựa sách thì in ra:
-- Danh sách mã các tựa sách vừa được sửa.

-- Danh sách mã tựa sách vừa được sửa và tên tác giả mới.
-- Danh sách mã tựa sách vừa được sửa và tên tác giả cũ.
-- Danh sách mã tựa sách vừa được sửa cùng tên tác giả cũ và tác giả mới.
--Gợi ý :
--+ Câu lệnh insert into T select... from ... cho phép insert cùng lúc nhiều dòng.
--+ Dùng bảng Inserted (hoặc/và Deleted).
--- Câu thông báo bằng Tiếng Việt ‘Vừa sửa thông tin của tựa sách có mã số xx’ với
--xx là mã tựa sách vừa được sửa.
--Gợi ý : Sách được sửa trong bảng Inserted (hoặc Deleted).
USE QLTV
GO
CREATE TRIGGER tg_SuaSach
ON Tuasach
AFTER UPDATE
AS
BEGIN
    DECLARE @UpdatedTitles NVARCHAR(MAX) = ''
    DECLARE @OldAuthors NVARCHAR(MAX) = ''
    DECLARE @NewAuthors NVARCHAR(MAX) = ''

    -- Danh sách mã các tựa sách vừa được sửa
    SELECT @UpdatedTitles = @UpdatedTitles + I.ma_tuasach + ', '
    FROM INSERTED I

    -- Danh sách mã tựa sách vừa được sửa và tên tác giả mới
    SELECT @NewAuthors = @NewAuthors + I.ma_tuasach + ' (' + I.tacgia + '), '
    FROM INSERTED I

    -- Danh sách mã tựa sách vừa được sửa và tên tác giả cũ
    SELECT @OldAuthors = @OldAuthors + I.ma_tuasach + ' (' + D.tacgia + '), '
    FROM DELETED D
    INNER JOIN INSERTED I ON D.ma_tuasach = I.ma_tuasach

    -- Danh sách mã tựa sách vừa được sửa cùng tên tác giả cũ và tác giả mới
    DECLARE @CommonAuthors NVARCHAR(MAX) = ''
    SELECT @CommonAuthors = @CommonAuthors + I.ma_tuasach + ' (' + D.tacgia + ' -> ' + I.tacgia + '), '
    FROM DELETED D
    INNER JOIN INSERTED I ON D.ma_tuasach = I.ma_tuasach
    WHERE D.tacgia <> I.tacgia

    -- Xóa dấu ',' cuối cùng trong các danh sách
    SET @UpdatedTitles = LEFT(@UpdatedTitles, LEN(@UpdatedTitles) - 1)
    SET @NewAuthors = LEFT(@NewAuthors, LEN(@NewAuthors) - 1)
    SET @OldAuthors = LEFT(@OldAuthors, LEN(@OldAuthors) - 1)
    SET @CommonAuthors = LEFT(@CommonAuthors, LEN(@CommonAuthors) - 1)

    -- In ra các thông báo
    IF @UpdatedTitles <> ''
        PRINT N'Vừa sửa thông tin của các tựa sách có mã số: ' + @UpdatedTitles

    IF @NewAuthors <> ''
        PRINT N'Vừa sửa thông tin của các tựa sách có mã số và tên tác giả mới: ' + @NewAuthors

    IF @OldAuthors <> ''
        PRINT N'Vừa sửa thông tin của các tựa sách có mã số và tên tác giả cũ: ' + @OldAuthors

    IF @CommonAuthors <> ''
        PRINT N'Vừa sửa thông tin của các tựa sách có mã số cùng tên tác giả cũ và mới: ' + @CommonAuthors
END
GO

--6. tg_KiemTraTrung
--Nội dung: Viết trigger khi Khi thêm mới một tựa sách thì kiểm tra xem đã có tựa
--sách trùng tên với tựa sách vừa được thêm hay không. Xử lý 2 trường hợp :
-- Trường hợp xử lý 1: chỉ thông báo vẫn cho insert
-- Trường hợp xử lý 2: thông báo và không cho insert
USE QLTV
GO
CREATE TRIGGER tg_KiemTraTrung
ON Tuasach
INSTEAD OF INSERT
AS
BEGIN
    DECLARE @TrungTen NVARCHAR(MAX) = ''

    -- Kiểm tra xem có tựa sách trùng tên với tựa sách vừa được thêm hay không
    SELECT @TrungTen = @TrungTen + tuasach + ', '
    FROM INSERTED I
    WHERE EXISTS (
        SELECT 1
        FROM Tuasach
        WHERE tuasach = I.tuasach
    )

    -- Xóa dấu ',' cuối cùng trong danh sách
    SET @TrungTen = LEFT(@TrungTen, LEN(@TrungTen) - 1)

    -- In ra thông báo và thực hiện insert tùy thuộc vào kết quả kiểm tra
    IF @TrungTen <> ''
    BEGIN
        PRINT 'Các tựa sách đã tồn tại: ' + @TrungTen
    END
    ELSE
    BEGIN
        INSERT INTO Tuasach (ma_tuasach, tuasach, tacgia, tomtat)
        SELECT ma_tuasach, tuasach, tacgia, tomtat
        FROM INSERTED;
    END
END
GO
