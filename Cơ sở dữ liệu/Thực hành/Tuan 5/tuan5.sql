USE MASTER
GO
if exists (select * from sysdatabases where name='quanlythuctap')
	drop database quanlythuctap
go
--BAI 1: Tạo CSDL có tên quanlythuctap bao gồm gồm các bảng
create database quanlythuctap
go
use quanlythuctap
go
if exists (select * from sysobjects where name='Sinhvien')
	drop database Sinhvien
go

CREATE TABLE Sinhvien
(
	masv		varchar(10)		primary key,
	ten			nvarchar(50)	not null,
	quequan		nvarchar(50)	not null,
	ngaysinh	smalldatetime	not null,
	hocluc		float			check (hocluc between 0 and 10),
)
go
if exists (select * from sysobjects where name='Detai')
	drop database Detai
go

CREATE TABLE Detai
(
	madt		varchar(10)		primary key,
	tendt		nvarchar(50)	not null,
	chunhiem	nvarchar(50)	not null,
	kinhphi		int				default 0	check (kinhphi < 100000000),
)
go
if exists (select * from sysobjects where name='Sinhvien_Detai')
	drop database Sinhvien_Detai
go

CREATE TABLE Sinhvien_Detai
(
	masv		varchar(10)		,
	madt		varchar(10)	,
	noithuctap	nvarchar(50)	not null,
	quangduong	nvarchar(50)	not null,
	ketqua		float		check (ketqua between 0 and 10),
	primary key(masv, madt),
	constraint fk_SVDE_SV foreign key (masv) references Sinhvien(masv),
	constraint fk_SVDE_DT foreign key (madt) references Detai(madt),
)
go

--2a: Cho biết sv <20 tuổi và có HL >8.5.
CREATE VIEW cau2_a as 
select * from Sinhvien 
where YEAR(GETDATE()) - YEAR(ngaysinh) <20 AND hocluc > 8.5 
go
--2b: Thông tin về đề tài có KP > 1 triệu đồng
CREATE VIEW cau2_b as 
select * from Detai 
where kinhphi > 1000000 
go

--2c: Danh sách sinh viên <20 tuổi, học lực và thực tập >8
CREATE VIEW cau2_c as 
select DISTINCT Sinhvien.*
from Sinhvien, Sinhvien_Detai
where YEAR(GETDATE()) - YEAR(ngaysinh) <20 AND hocluc > 8.0 AND ketqua > 8.0
go

--2d: Danh sách các chủ nhiệm đề tài có sinh viên quê ở TPHCM tham gia
CREATE VIEW cau2_d as 
select chunhiem 
from Sinhvien sv, Sinhvien_Detai svdt, Detai dt
where svdt.masv = sv.masv AND svdt.madt = dt.madt AND quequan = 'TPHCM'
go

--2e: Cho thông tin về sinh viên sinh trước năm 1980 và quê ở Hải Phòng
CREATE VIEW cau2_e as 
select * 
from Sinhvien 
where YEAR(ngaysinh) < 1980 AND quequan = N'Hải Phòng'
go

--2f: Điểm trung bình của sinh viên quê ở Hà Nội
CREATE VIEW cau2_f as 
select	AVG (ketqua) as DTB 
from Sinhvien sv , Sinhvien_Detai svdt
where svdt.masv = sv.masv AND quequan = N'Hà Nội'
go

--2g: Số tỉnh có sinh viên đến thực tập theo đề tài 5
CREATE VIEW cau2_g as 
select COUNT(DISTINCT quequan) as N'Số tỉnh'
from Sinhvien sv, Sinhvien_Detai svdt
where sv.masv = svdt.masv AND svdt.madt = '5'
go

--2h: Danh sách các tỉnh và số sinh viên quê ở tỉnh đó, nhóm theo quê quán
CREATE VIEW cau2_h as 
select quequan as 'Tỉnh', COUNT (DISTINCT masv) as N'Số SV quê ở tỉnh' 
from Sinhvien 
group by quequan
go

insert into  Sinhvien values ('52200154', N'Trùng Dương', N'An Giang', '2004-01-01', '9.0')
insert into Sinhvien values ('52200087', N'Thanh Duy', N'Kiên Giang', '2004-07-01', '8.9')
insert into Sinhvien values ('52200071', N'Quốc Duy', N'An Giang', '2004-06-15', '8.8')
insert into Sinhvien values ('52200021', N'Hoài Nam', N'Tiền Giang', '2004-03-01', '7.0')
insert into Sinhvien values ('52200001', N'Hồng Quang', N'Hà Nội', '2004-02-04', '7.5')
insert into Sinhvien values ('52200002', N'Mỹ Duyên', N'TPHCM', '2004-01-12', '7.9')

insert into Sinhvien values ('52200003', N'Hải Yến', N'Hải Phòng', '1978-01-12', '6.5')
insert into Sinhvien values ('52200004', N'Phương Trang', N'Hải Phòng', '1970-01-12', '6.9')
insert into Sinhvien values ('52200005', N'Hải Yến', N'Hải Phòng', '1960-01-12', '6.5')

insert into Sinhvien values ('52200006', N'Thanh Vy', N'Hà Nội', '2001-01-12', '6.7')
insert into Sinhvien values ('52200007', N'Tiểu Long', N'Hà Nội', '2003-01-12', '6.7')

insert into Sinhvien values ('52200008', N'Thanh Long', N'Lâm Đồng', '2004-01-12', '6.7')
insert into Sinhvien values ('52200009', N'Bạch Long', N'Lâm Đồng', '2004-01-12', '9.0')


insert into Detai values ('D001', N'Lập trình AI', N'CN001', '90000000')
insert into Detai values ('D002', N'Phần cứng', N'CN002', '10000000')
insert into Detai values ('D003', N'Lập trình nhúng', N'CN003', '5000000')
insert into Detai values ('D004', N'CSDL', N'CN004', '9000000')
insert into Detai values ('D005', N'Lập trình C', N'CN005', '6000000')
insert into Detai values ('D006', N'Lập trình Java', N'CN006', '1000000')
insert into Detai values ('5', N'Thiết Kế Đồ Họa', N'CN007', '7000000')
insert into Detai values ('1',N'Kinh doan quốc tế', N'CN008', '5500000')

insert into Sinhvien_Detai values ('52200154', '1', 'TPHCM', '20km', '9.0')
insert into Sinhvien_Detai values ('52200087', '1', 'TPHCM', '15km', '9.5')
insert into Sinhvien_Detai values ('52200021', '1', 'TPHCM', '17km', '7.0')
insert into Sinhvien_Detai values ('52200071', '1', 'TPHCM', '5km', '8.9')
insert into Sinhvien_Detai values ('52200001', '1', 'TPHCM', '7km', '8.0')
insert into Sinhvien_Detai values ('52200002', '1', 'TPHCM', '6km', '8.7')
insert into Sinhvien_Detai values ('52200003', '1', 'TPHCM', '9km', '8.2')

insert into Sinhvien_Detai values ('52200154', 'D001', 'TPHCM', '5km', '8')
insert into Sinhvien_Detai values ('52200087', 'D001', 'TPHCM', '6km', '8')
insert into Sinhvien_Detai values ('52200071', 'D001', 'TPHCM', '5km', '8')
insert into Sinhvien_Detai values ('52200154', 'D002', 'TPHCM', '6km', '8.5')
insert into Sinhvien_Detai values ('52200087', 'D002', 'TPHCM', '6km', '8.5')
insert into Sinhvien_Detai values ('52200071', 'D002', 'TPHCM', '6km', '8.5')
insert into Sinhvien_Detai values ('52200002', 'D002', 'TPHCM', '40km', '8.5')
insert into Sinhvien_Detai values ('52200002', 'D001', 'TPHCM', '39km', '8.6')
insert into Sinhvien_Detai values ('52200006', 'D001', 'TPHCM', '33km', '8.5')
insert into Sinhvien_Detai values ('52200007', 'D001', 'TPHCM', '12km', '9.0')


insert into Sinhvien_Detai values ('52200154', '5', 'TPHCM', '20km', '9.0')
insert into Sinhvien_Detai values ('52200087', '5', 'TPHCM', '15km', '9.5')
insert into Sinhvien_Detai values ('52200021', '5', 'TPHCM', '17km', '7.0')
insert into Sinhvien_Detai values ('52200071', '5', 'TPHCM', '5km', '8.9')
insert into Sinhvien_Detai values ('52200001', '5', 'TPHCM', '7km', '8.0')
insert into Sinhvien_Detai values ('52200002', '5', 'TPHCM', '6km', '8.7')
insert into Sinhvien_Detai values ('52200003', '5', 'TPHCM', '9km', '8.2')



insert into Sinhvien_Detai values ('52200008', 'D001', 'TPHCM', '6km', '8.7')
insert into Sinhvien_Detai values ('52200009', 'D001', 'TPHCM', '9km', '6.6')
insert into Sinhvien_Detai values ('52200154', 'D003', 'An Giang','9km', '6.6')

select * from Sinhvien
select * from Detai
select * from Sinhvien_Detai



select * from cau2_a



--3a: Các đề tài từ 2 sinh viên trở lên đăng ký tham gia
SELECT Detai.madt, COUNT(DISTINCT masv) AS SLSV
FROM Detai, Sinhvien_Detai
WHERE Sinhvien_Detai.madt = Detai.madt
GROUP BY Detai.madt
Having COUNT(DISTINCT masv) >=2


--3b: Danh sách các sinh viên học giỏi hơn sinh viên ở TPHCM
SELECT * FROM Sinhvien
WHERE quequan <> 'TPHCM' AND hocluc > ALL (
						SELECT hocluc 
						FROM Sinhvien
						WHERE quequan = 'TPHCM')

--3c: Cộng thêm thêm 2 điểm thực tập cho sinh viên quê ở Lâm Đồng, điểm kết quả cuối
--cùng không được vượt quá 10, nếu vượt quá 10 thì chỉ lấy 10 điểm.

UPDATE Sinhvien_Detai
SET ketqua = (
	CASE WHEN ketqua + 2.0 <= 10 THEN ketqua + 2.0 
	ELSE 10
	END
	)
FROM Sinhvien sv, Sinhvien_Detai svdt
WHERE sv.masv = svdt.masv AND quequan = N'Lâm Đồng'

SELECT * FROM Sinhvien_Detai

--3d: Cho biết danh sách các sinh viên thực tập tại quê nhà
SELECT DISTINCT sv.*, noithuctap
FROM Sinhvien sv, Sinhvien_Detai svdt
WHERE sv.masv = svdt.masv AND svdt.noithuctap = sv.quequan

--3e: Các đề tài không có sinh viên nào tham gia
SELECT * 
FROM Detai
WHERE madt NOT IN (
			SELECT madt
			FROM Sinhvien_Detai)

--3f: Danh sách các đề tài có sinh viên học giỏi nhất lớp tham gia
SELECT dt.*, sv.*
FROM Detai dt, Sinhvien sv, Sinhvien_Detai svdt
WHERE svdt.masv = sv.masv AND svdt.madt = dt.madt AND sv.hocluc >= ALL (
												SELECT hocluc
												FROM Sinhvien)

--3g: Danh sách các đề tài không có sinh viên học kém nhất lớp tham gia
SELECT *
FROM Detai
WHERE madt NOT IN (
    SELECT madt
    FROM Sinhvien_Detai
    WHERE ketqua = (
        SELECT MIN(ketqua)
        FROM Sinhvien_Detai
        WHERE madt = Detai.madt
    )
)
--3h: Danh sách các sinh vien thực tập theo đề tài có kinh phí > 1/5 tổng kinh phí cho các
--đề tài
SELECT SV.*,DT.kinhphi
FROM Sinhvien SV, Detai DT, Sinhvien_Detai SVDT
WHERE SVDT.madt = DT.madt AND SVDT.masv = SV.masv AND kinhphi > (
						SELECT SUM(kinhphi)/5
						FROM Detai)

--3i: Danh sách các sinh viên có điểm học tập cao hơn điểm thực tập trung bình của đề tài
--có mã số là 1

SELECT SV.*
FROM Sinhvien SV, Sinhvien_Detai SVDT
WHERE SV.masv = SVDT.masv AND SVDT.madt = '1' AND SV.hocluc > (
    SELECT AVG(ketqua)
    FROM Sinhvien_Detai
    WHERE madt = '1'
)