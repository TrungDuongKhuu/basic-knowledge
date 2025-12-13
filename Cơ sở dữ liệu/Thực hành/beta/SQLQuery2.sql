USE MASTER
GO
if exists (select * from sysdatabases where name='quanlysinhvien')
	drop database quanlysinhvien
go
create database quanlysinhvien
go
use quanlysinhvien 
go
if exists (select * from sysobjects where name='KHOA')
	drop database KHOA
go
create table KHOA 
(
	makhoa			varchar(10)			primary key,
	tenkhoa			nvarchar(50)		not null
)
go
if exists (select * from sysobjects where name='SINHVIEN')
	drop database SINHVIEN
go
create table SINHVIEN 
(
	hoSV			nvarchar(10)		not null,
	tenSV			nvarchar(40)		not null,
	maSV			varchar(10)			primary key,
	ngaysinh		smalldatetime		not null,
	phai			nvarchar(5)			not null,
	makhoa			varchar(10)			not null,
	constraint fk_SINHVIEN_KHOA foreign key (makhoa) references KHOA(makhoa)

)
go

if exists (select * from sysobjects where name='MONHOC')
	drop database MONHOC
go

create table MONHOC
(
	tenMH			nvarchar(50)		not null,
	maMH			varchar(10)			primary key,
	sotiet			smallint			not null
)
go
if exists (select * from sysobjects where name='KETQUA')
	drop database KETQUA
go
create table KETQUA
(
	maSV			varchar(10)			,
	maMH			varchar(10)			,
	lanthi			smallint			,
	diem			float				not null,
	primary key(maSV, maMH, lanthi)		,
	constraint fk_KETQUA_SINHVIEN foreign key (maSV) references SINHVIEN(maSV),
	constraint fk_KETQUA_MONHOC foreign key (maMH) references MONHOC(maMH)
)
go

--YEU CAU 1 TAO CSDL, BANG, KHOA NGOAI NHU TREN 

--YEU CAU 2 
alter table KETQUA drop fk_KETQUA_SINHVIEN
alter table KETQUA drop fk_KETQUA_MONHOC

--YEU CAU 3
alter table SINHVIEN DROP fk_SINHVIEN_KHOA
drop table KHOA
drop table MONHOC

--YEU CAU 4
if exists (select * from sysobjects where name='KHOA')
	drop database KHOA
go
create table KHOA 
(
	makhoa			varchar(10)			primary key,
	tenkhoa			nvarchar(50)		not null
)
go
if exists (select * from sysobjects where name='MONHOC')
	drop database MONHOC
go
create table MONHOC
(
	tenMH			nvarchar(50)		not null,
	maMH			varchar(10)			primary key,
	sotiet			smallint			not null

)
go

alter table KETQUA add constraint fk_KETQUA_SINHVIEN foreign key (maSV) references SINHVIEN(maSV)
alter table KETQUA add constraint fk_KETQUA_MONHOC foreign key (maMH) references MONHOC(maMH)
go

--YEU CAU 5
alter table SINHVIEN  alter column hoSV nvarchar(20)
INSERT INTO SINHVIEN
VALUES ('Tran Minh', 'Son', 'S001', '1985-05-01', 'Nam', 'CNTT'),
       ('Nguyen Quoc', 'Bao', 'S002', '1986-06-15', 'Nam', 'CNTT'),
       ('Phan Anh', 'Tung', 'S003', '1983-12-20', 'Nam', 'QTKD'),
       ('Bui Thi Anh', 'Thu', 'S004', '1985-02-01', 'Nu', 'QTKD'),
       ('Le Thi Lan', 'Anh', 'S005', '1987-07-03', 'Nu', 'DTVT'),
       ('Nguyen Thi', 'Lam', 'S006', '2984-11-25', 'Nu', 'DTVT'),
       ('Phan Thi', 'Ha', 'S007', '1988-07-03', 'Nu', 'CNTT'),
       ('Tran The', 'Dung', 'S008', '1985-10-21', 'Nam', 'CNTT');


insert into MONHOC
	values	('Anh Van','AV',45),
			('Co So Du Lieu','CSDL',45),
			('Ky Thuat Lap Trinh','KTLT',60),
			('Ke Toan Tai Chinh','KTTC',45),
			('Toan Cao Cap','TCC',60),
			('Tin Hoc Van Phong','THVP',30),
			('Tri Tue Nhan Tao','TTNT',45)

insert into KHOA
	values	('AVAN','Khoa Anh Van'),
			('CNTT','Cong Nghe Thong Tin'),
			('DTVT','Dien Tu Vien Thong'),
			('QTKD','Quan Tri Kinh Doanh')

insert into KETQUA
	values	('S001','CSDL',1,4),
			('S001','TCC',1,6),
			('S002','CSDL',1,3),
			('S002','CSDL',2,6),
			('S003','KTTC',1,5),
			('S004','AV',1,8),
			('S004','THVP',1,4),
			('S004','THVP',2,8),
			('S006','TCC',1,5),
			('S007','AV',1,2),
			('S007','AV',2,9),
			('S007','KTLT',1,6),
			('S008','AV',1,7)

--YEU CAU 6
update MONHOC set sotiet = 30 where (tenMH = 'Tri Tue Nhan Tao')

--YEU CAU 7
delete from KETQUA where (maSV = 'S001')

--YEU CAU 8
insert into KETQUA
	values	('S007','AV',1,2)

--YEU CAU 9
update SINHVIEN set hoSV = 'Nguyen Van',phai = 'Nam' where (hoSV = 'Nguyen Thi' AND phai ='Nu')

--YEU CAU 10
update SINHVIEN set makhoa = 'CNTT' where (hoSV = 'Le Thi Lan' and tenSV = 'Anh')


CREATE FUNCTION fcaub()
RETURNS TABLE
AS
RETURN (
    SELECT SINHVIEN.maSV, hoSV+' '+tenSV AS HoTenSV, YEAR(ngaysinh) AS NamSinh, AVG(diem) AS DiemTrungBinh
    FROM SINHVIEN, KETQUA
    WHERE SINHVIEN.maSV = KETQUA.maSV
    GROUP BY SINHVIEN.maSV, hoSV+' '+tenSV, YEAR(ngaysinh)
    HAVING AVG(diem) > 5
);
select * from fcaub()
	

