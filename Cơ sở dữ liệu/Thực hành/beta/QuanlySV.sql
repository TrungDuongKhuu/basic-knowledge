create database QuanlySV 
go
use QuanlySV
go
create table Khoa
(
	MaKhoa			varchar(10)		primary key,
	Ten				varchar(10)		not null,
	NamThanhLap		smallint		not null
)
go
create table SinhVien
(
	Tensv		nvarchar(50)		not null, 
	Masv		varchar(20)			primary key,
	namsinh		smallint			not null,
	MaKhoa		varchar(10)			not null,
	constraint	fk_SinhVien_Khoa foreign key (MaKhoa) references Khoa(MaKhoa)
)
go
create table MonHoc
(
	Tenmh		varchar(15)			not null,
	Mamh		nvarchar(20)		primary key,
	TinChi		smallint			not null,
	MaKhoa		varchar(10)			not null
	constraint	fk_MonHoc_Khoa foreign key (MaKhoa) references Khoa(MaKhoa)
)
go
create table DieuKien
(
	Mamh		nvarchar(20)		,
	Mamh_truoc	nvarchar(20)		,
	primary key (Mamh, Mamh_truoc)	,
	constraint	fk_DieuKien_MonHoc_mh foreign key (Mamh) references MonHoc(Mamh),
	constraint	fk_DieuKien_MonHoc_mhtrc foreign key (Mamh_truoc) references MonHoc(Mamh)
)
go
create table HocPhan
(
	Mahp		nvarchar(20)		primary key,
	Mamh		nvarchar(20)		not null,
	HocKy		varchar(10)			not null,
	Nam			smallint			not null,
	GiaoVien    nvarchar(50)		not null,
	constraint	fk_HocPhan_MonHoc foreign key (Mamh) references MonHoc(Mamh)
)
go
create table KetQua
(
	Masv		varchar(20)			,
	Mahp		nvarchar(20)		,
	Diem		varchar(3)			not null,
	primary key (Masv, Mahp)		,
	constraint	fk_KetQua_SinhVien foreign key (Masv) references SinhVien(Masv),
	constraint	fk_KetQua_HocPhan foreign key (Mahp) references HocPhan(Mahp)
)
go
