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
("admin", "Quản trị viên", "admin@gmail.com", "Nam", "2004/01/01", "0000000000", "Quản lý", "$2y$10$931OhhXYyK9kXsVDJg.agOR01FaPCW1V35afsWXHCSbwCKtdADgrG", 1, "../avatar/admin.jpg"),
("staff", "Nhân viên", "staff@gmail.com", "Nữ", "2004/01/02", "0000000000", "Bán hàng", "$2y$10$931OhhXYyK9kXsVDJg.agOR01FaPCW1V35afsWXHCSbwCKtdADgrG", 1, "../avatar/admin.jpg");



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

INSERT INTO PRODUCT(idProduct, nameProduct, cost, price, category, img, entered, selled, remain)
VALUES
("IP0001", "Iphone 15 - 125GB", 15000000, 19000000, "iPhone", "../product/IP0001.jpg", 100, 50, 50),
("IP0002", "Iphone 15 - 125GB", 16000000, 22000000, "iPhone", "../product/IP0002.jpg",  90, 30, 60),
("IP0003", "Iphone 15 - 125GB", 18000000, 25000000, "iPhone", "../product/IP0003.jpg",  50, 10, 40),
("IP0004", "Iphone 15 - 125GB", 17000000, 29000000, "iPhone", "../product/IP0004.jpg",  22, 12, 10),
("MA0001", "Macbook Air M1 - 256GB", 15000000, 18000000, "Macbook", "../product/MA0001.jpg", 35, 5, 30),
("ID0001", "Ipad pro 11inch", 18000000, 21000000, "iPad", "../product/ID0001.jpg", 72, 32, 40),
("AP0001", "Airpods pro 1", 3000000, 5000000, "AirPods", "../product/AP0001.jpg",  99, 32, 67),
("AW0001", "Apple Watch SE 44mm", 5000000, 7000000, "Apple Watch", "../product/AW0001.jpg", 32, 2, 30),
("AV0001", "Apple Vision Pro", 100000000, 130000000, "Apple Vision", "../product/AV0001.jpg", 74, 24, 50),
("IP0005", "Iphone 15 - 256GB", 17000000, 21000000, "iPhone", "../product/IP0005.jpg", 110, 60, 50),
("IP0006", "Iphone 15 Pro Max - 512GB", 20000000, 25000000, "iPhone", "../product/IP0006.jpg", 80, 40, 40),
("IP0007", "Iphone 15 - 128GB", 16000000, 20000000, "iPhone", "../product/IP0007.jpg", 70, 30, 40),
("MA0002", "Macbook Pro M2 - 512GB", 30000000, 35000000, "Macbook", "../product/MA0002.jpg", 25, 10, 15),
("ID0002", "Ipad mini 6", 12000000, 14000000, "iPad", "../product/ID0002.jpg", 60, 20, 40),
("AP0002", "Airpods pro 2", 4000000, 6000000, "AirPods", "../product/AP0002.jpg", 80, 20, 60),
("AW0002", "Apple Watch Series 7", 7000000, 9000000, "Apple Watch", "../product/AW0002.jpg", 40, 10, 30),
("AV0002", "Apple Vision 2", 110000000, 140000000, "Apple Vision", "../product/AV0002.jpg", 60, 15, 45),
("IP0008", "Iphone 14 - 256GB", 15000000, 19000000, "iPhone", "../product/IP0008.jpg", 90, 45, 45),
("IP0009", "Iphone 14 Pro - 512GB", 18000000, 23000000, "iPhone", "../product/IP0009.jpg", 85, 35, 50),
("IP0010", "Iphone 14 Pro Max - 1TB", 22000000, 27000000, "iPhone", "../product/IP0010.jpg", 65, 25, 40),
("MA0003", "Macbook Air M2 - 256GB", 17000000, 20000000, "Macbook", "../product/MA0003.jpg", 45, 15, 30),
("ID0003", "Ipad Air 5", 15000000, 18000000, "iPad", "../product/ID0003.jpg", 50, 20, 30),
("AP0003", "Airpods 3", 3000000, 4500000, "AirPods", "../product/AP0003.jpg", 70, 25, 45),
("AW0003", "Apple Watch Series 6", 6000000, 8000000, "Apple Watch", "../product/AW0003.jpg", 50, 15, 35),
("AV0003", "Apple Vision Ultra", 120000000, 150000000, "Apple Vision", "../product/AV0003.jpg", 55, 20, 35),
("IP0011", "Iphone 13 - 128GB", 12000000, 15000000, "iPhone", "../product/IP0011.jpg", 100, 60, 40),
("IP0012", "Iphone 13 Mini - 256GB", 14000000, 17000000, "iPhone", "../product/IP0012.jpg", 90, 50, 40),
("MA0004", "Macbook Pro M1 - 1TB", 32000000, 37000000, "Macbook", "../product/MA0004.jpg", 30, 10, 20),
("ID0004", "Ipad 9th Gen - 64GB", 10000000, 12000000, "iPad", "../product/ID0004.jpg", 80, 30, 50),
("AP0004", "Airpods Max", 8000000, 10000000, "AirPods", "../product/AP0004.jpg", 50, 20, 30),
("AW0004", "Apple Watch Series 5", 5000000, 7000000, "Apple Watch", "../product/AW0004.jpg", 60, 20, 40),
("AV0004", "Apple Vision Pro Max", 130000000, 160000000, "Apple Vision", "../product/AV0004.jpg", 40, 10, 30);

