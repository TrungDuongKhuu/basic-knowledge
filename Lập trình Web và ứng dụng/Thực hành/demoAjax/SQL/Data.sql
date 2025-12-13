DROP DATABASE IF EXISTS STORE;

create database STORE;
use STORE;


-- NHÂN SỰ -------------------------------------------------------------------------
create table STAFF
(
	username	varchar(50)			PRIMARY KEY,
    fullname	nvarchar(50),
    email		varchar(50)	,
    gender		nvarchar(3),
    dateBirth	date,
    phone		varchar(10)	,
    roled		varchar(10)	,
    pwd			varchar(100),
    actived		int,
    img			varchar(50),
    created  timestamp DEFAULT CURRENT_TIMESTAMP
);

insert into STAFF (username, fullname, email, gender, dateBirth, phone, roled, pwd, actived, img) 
values
("admin", "Quản trị viên", "admin@gmail.com", "Nam", "2004/01/01", "0000000000", "Quản lý", "$2y$10$931OhhXYyK9kXsVDJg.agOR01FaPCW1V35afsWXHCSbwCKtdADgrG", 1, "../avatar/admin.png"),
("staff", "Nhân viên", "staff@gmail.com", "Nữ", "2004/01/02", "0000000000", "Bán hàng", "$2y$10$931OhhXYyK9kXsVDJg.agOR01FaPCW1V35afsWXHCSbwCKtdADgrG", 1, "../avatar/admin.png");



-- SẢN PHẨM -------------------------------------------------------------------------

create table PRODUCT
(
    idProduct	varchar(10)		PRIMARY KEY,
    nameProduct	nvarchar(50),
    cost		int,
    price		int,
    category	varchar(20),
    img			varchar(255),
    entered		int				default 0,
    selled		int				default 0,
    remain		int				default 0
);

insert into PRODUCT(idProduct, nameProduct, cost, price, category, img, entered, selled, remain)
values
("IP0001", "Iphone 15 - 125GB", 15000000, 19000000, "iPhone", "../product/IP0001.png", 100, 50, 50),
("IP0002", "Iphone 15 - 125GB", 16000000, 22000000, "iPhone", "../product/IP0002.png",  90, 30, 60),
("IP0003", "Iphone 15 - 125GB", 18000000, 25000000, "iPhone", "../product/IP0003.png",  50, 10, 40),
("IP0004", "Iphone 15 - 125GB", 17000000, 29000000, "iPhone", "../product/IP0004.png",  22, 12, 10),
("MA0001", "Macbook Air M1 - 256GB", 15000000, 18000000, "Macbook", "../product/MA0001.png", 35, 5, 30),
("ID0001", "Ipad pro 11inch", 18000000, 21000000, "iPad", "../product/ID0001.png", 72, 32, 40),
("AP0001", "Airpods pro 1", 3000000, 5000000, "AirPods", "../product/AP0001.png",  99, 32, 67),
("AW0001", "Apple Watch SE 44mm", 5000000, 7000000, "Apple Watch", "../product/IP0004.png", 32, 2, 30),
("AV0001", "Apple Vision Pro", 100000000, 130000000, "Apple Vision", "../product/IP0004.png", 74, 24, 50);
