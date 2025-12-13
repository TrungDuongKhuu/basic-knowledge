
use master
go
if exists (select * from sysdatabases where name='NGK')
	drop database NGK
go
create database NGK
go
use NGK
go
create table loaiNGK
(
	maloai varchar(10) primary key,
	tenloai nvarchar(20) unique
)
go
create table NGK
(
	MaNGK varchar(10) primary key,
	TenNGK nvarchar(30) unique,
	--DVT nvarchar(10) check (DVT='lon'and DVT='thung'),
	DVT nvarchar(10) ,
	Soluong int,
	Dongia float,
	MaloaiNGK varchar(10),
	diachi nvarchar(50) default N'chưa có',
	ngaylap smalldatetime default getDate(),
	check (DVT in ('lon','thung')),
	check (Soluong>0 and Dongia>0),
	constraint fk_NGK_loaiNGK foreign key (MaloaiNGK) references loaiNGK(maloai)
)
go
insert into loaiNGK values('Bia',N'Bia')
insert into loaiNGK values('NN',N'Nước ngọt')

go
select * from loaiNGK 
insert into NGK(MaNGK,TenNGK,DVT, Soluong, Dongia,MaloaiNGK)
 values ('BiaSG',N'Bia sài gòn','thung',10,200000,'Bia')

insert into NGK(MaNGK,TenNGK,DVT, Soluong, Dongia,MaloaiNGK)
 values ('Bia1',N'Bia 1','lon',10,300000,'NN')

 insert into NGK(MaNGK,TenNGK,DVT, Soluong, Dongia,MaloaiNGK, diachi)
 values ('Bia2',N'Bia 3','lon',10,300000,'NN', N'Nguyễn Hữu Thọ')

 insert into NGK
 values ('Bia3',N'Bia 4','lon',10,300000,'NN', N'Nguyễn Hữu Thọ', '2022-10-01')
 select * from NGK 
 update NGK
 set ngaylap = '1990/07/05'
 where MaNGK = 'Bia3'
  select * from NGK
delete from NGK 
where MaloaiNGK = 'Bia1'
  select * from NGK


