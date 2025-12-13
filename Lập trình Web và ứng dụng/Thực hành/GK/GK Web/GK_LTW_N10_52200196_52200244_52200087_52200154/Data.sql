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

-- KHÁCH HÀNG -------------------------------------------------------------------------

create table CUSTOMER
(
    fullName	nvarchar(50),
    address		nvarchar(100),
    phone		varchar(10)			PRIMARY KEY
);

-- HÓA ĐƠN -------------------------------------------------------------------------

create table BILL
(
    idBill			varchar(9)		PRIMARY KEY,
    fullname		varchar(50),
    address			varchar(100),
    phone			varchar(10),
    created			date,
    total			int,
    
    FOREIGN KEY (phone) REFERENCES CUSTOMER(phone)
);

-- CHI TIẾT -------------------------------------------------------------------------

create table DETAIL 
(
	idBill		varchar(12),
    idProduct	varchar(10),
    quantity	int,
	
    PRIMARY KEY (idBill, idProduct),
    FOREIGN KEY (idBill) REFERENCES BILL(idBill)
);
ALTER TABLE DETAIL
MODIFY COLUMN quantity BIGINT;

-- INSERT DATABASE

insert into STAFF (username, fullname, email, gender, dateBirth, phone, roled, pwd, actived, img) 
values
("admin", "Quản trị viên", "admin@gmail.com", "Nam", "2004/01/01", "0000000000", "Quản lý", "$2y$10$931OhhXYyK9kXsVDJg.agOR01FaPCW1V35afsWXHCSbwCKtdADgrG", 1, "../avatar/admin.png"),
("staff", "Nhân viên", "staff@gmail.com", "Nữ", "2004/01/02", "0000000000", "Bán hàng", "$2y$10$931OhhXYyK9kXsVDJg.agOR01FaPCW1V35afsWXHCSbwCKtdADgrG", 1, "../avatar/admin.png");

insert into CUSTOMER (fullName, address, phone) values
("Nguyễn Thanh Duy", "Kiên Giang", "0834828525"),
("Huỳnh Kiến Đông Duy", "Đồng Tháp", "0909333678"),
("Khưu Trùng Dương", "An Giang", "0364912107"),
("Nguyễn Quốc Duy", "An Giang", "0363733898");

insert into BILL values
("240518001", "Nguyễn Thanh Duy", "Kiên Giang", "0834828525", "2024/05/18", 1000000),
("240518002", "Nguyễn Quốc Duy", "Kiên Giang", "0363733898", "2024/05/18", 2000000),
("240518003", "Nguyễn Thanh Duy", "Kiên Giang", "0834828525", "2024/05/18", 3000000),
("240517001", "Khưu Trùng Dương", "Kiên Giang", "0364912107", "2024/05/17", 4000000);

insert into DETAIL (idBill, idProduct, quantity) values 
("240518001", "IP0001", 3),
("240518001", "MA0001", 5),
("240518002", "IP0002", 3),
("240518002", "AP0001", 10);

INSERT INTO PRODUCT(idProduct, nameProduct, cost, price, category, img, entered, selled, remain)
VALUES
("IP0013", "Iphone 15 - 125GB", 15000000, 19500000, "iPhone", "../product/IP0001.jpg", 120, 70, 50),
("IP0014", "Iphone 15 - 125GB", 16000000, 22500000, "iPhone", "../product/IP0002.jpg", 95, 40, 55),
("IP0015", "Iphone 15 - 125GB", 18000000, 25500000, "iPhone", "../product/IP0003.jpg", 60, 20, 40),
("IP0016", "Iphone 15 - 125GB", 17000000, 29500000, "iPhone", "../product/IP0004.jpg", 30, 15, 15),
("MA0005", "Macbook Air M1 - 256GB", 15000000, 18500000, "Macbook", "../product/MA0001.jpg", 40, 10, 30),
("ID0005", "Ipad pro 11inch", 18000000, 21500000, "iPad", "../product/ID0001.jpg", 80, 35, 45),
("AP0005", "Airpods pro 1", 3000000, 5100000, "AirPods", "../product/AP0001.jpg", 105, 35, 70),
("AW0005", "Apple Watch SE 44mm", 5000000, 7100000, "Apple Watch", "../product/AW0001.jpg", 35, 5, 30),
("AV0005", "Apple Vision Pro", 100000000, 131000000, "Apple Vision", "../product/AV0001.jpg", 80, 25, 55),
("IP0017", "Iphone 15 - 256GB", 17000000, 21500000, "iPhone", "../product/IP0005.jpg", 115, 65, 50),
("IP0018", "Iphone 15 Pro Max - 512GB", 20000000, 25500000, "iPhone", "../product/IP0006.jpg", 85, 45, 40),
("IP0019", "Iphone 15 - 128GB", 16000000, 20500000, "iPhone", "../product/IP0007.jpg", 75, 35, 40),
("MA0006", "Macbook Pro M2 - 512GB", 30000000, 35500000, "Macbook", "../product/MA0002.jpg", 30, 15, 15),
("ID0006", "Ipad mini 6", 12000000, 14500000, "iPad", "../product/ID0002.jpg", 65, 25, 40),
("AP0006", "Airpods pro 2", 4000000, 6100000, "AirPods", "../product/AP0002.jpg", 85, 25, 60),
("AW0006", "Apple Watch Series 7", 7000000, 9100000, "Apple Watch", "../product/AW0002.jpg", 45, 15, 30),
("AV0006", "Apple Vision 2", 110000000, 141000000, "Apple Vision", "../product/AV0002.jpg", 65, 20, 45),
("IP0020", "Iphone 14 - 256GB", 15000000, 19500000, "iPhone", "../product/IP0008.jpg", 95, 50, 45),
("IP0021", "Iphone 14 Pro - 512GB", 18000000, 23500000, "iPhone", "../product/IP0009.jpg", 90, 40, 50),
("IP0022", "Iphone 14 Pro Max - 1TB", 22000000, 27500000, "iPhone", "../product/IP0010.jpg", 70, 30, 40),
("MA0007", "Macbook Air M2 - 256GB", 17000000, 20500000, "Macbook", "../product/MA0003.jpg", 50, 20, 30),
("ID0007", "Ipad Air 5", 15000000, 18500000, "iPad", "../product/ID0003.jpg", 55, 25, 30),
("AP0007", "Airpods 3", 3000000, 4600000, "AirPods", "../product/AP0003.jpg", 75, 30, 45),
("AW0007", "Apple Watch Series 6", 6000000, 8100000, "Apple Watch", "../product/AW0003.jpg", 55, 20, 35),
("AV0007", "Apple Vision Ultra", 120000000, 151000000, "Apple Vision", "../product/AV0003.jpg", 60, 25, 35),
("IP0023", "Iphone 13 - 128GB", 12000000, 15500000, "iPhone", "../product/IP0011.jpg", 105, 65, 40),
("IP0024", "Iphone 13 Mini - 256GB", 14000000, 17500000, "iPhone", "../product/IP0012.jpg", 95, 55, 40),
("MA0008", "Macbook Pro M1 - 1TB", 32000000, 37500000, "Macbook", "../product/MA0004.jpg", 35, 15, 20),
("ID0008", "Ipad 9th Gen - 64GB", 10000000, 12500000, "iPad", "../product/ID0004.jpg", 85, 35, 50),
("AP0008", "Airpods Max", 8000000, 10100000, "AirPods", "../product/AP0004.jpg", 55, 25, 30),
("AW0008", "Apple Watch Series 5", 5000000, 7100000, "Apple Watch", "../product/AW0004.jpg", 65, 25, 40),
("AV0008", "Apple Vision Pro Max", 130000000, 161000000, "Apple Vision", "../product/AV0004.jpg", 45, 15, 30),
("IP0025", "Iphone 15 - 125GB", 15500000, 20000000, "iPhone", "../product/IP0001.jpg", 110, 60, 50),
("IP0026", "Iphone 15 - 125GB", 16500000, 23000000, "iPhone", "../product/IP0002.jpg", 100, 45, 55),
("IP0027", "Iphone 15 - 125GB", 18500000, 26000000, "iPhone", "../product/IP0003.jpg", 70, 25, 45),
("IP0028", "Iphone 15 - 125GB", 17500000, 30000000, "iPhone", "../product/IP0004.jpg", 40, 20, 20),
("MA0009", "Macbook Air M1 - 256GB", 15500000, 19000000, "Macbook", "../product/MA0001.jpg", 45, 15, 30),
("ID0009", "Ipad pro 11inch", 18500000, 22000000, "iPad", "../product/ID0001.jpg", 85, 40, 45),
("AP0009", "Airpods pro 1", 3100000, 5200000, "AirPods", "../product/AP0001.jpg", 110, 40, 70),
("AW0009", "Apple Watch SE 44mm", 5100000, 7200000, "Apple Watch", "../product/AW0001.jpg", 40, 10, 30),
("AV0009", "Apple Vision Pro", 101000000, 132000000, "Apple Vision", "../product/AV0001.jpg", 85, 30, 55),
("IP0029", "Iphone 15 - 256GB", 17500000, 22000000, "iPhone", "../product/IP0005.jpg", 120, 70, 50),
("IP0030", "Iphone 15 Pro Max - 512GB", 20500000, 26000000, "iPhone", "../product/IP0006.jpg", 90, 50, 40),
("IP0031", "Iphone 15 - 128GB", 16500000, 21000000, "iPhone", "../product/IP0007.jpg", 80, 40, 40),
("MA0010", "Macbook Pro M2 - 512GB", 30500000, 36000000, "Macbook", "../product/MA0002.jpg", 35, 20, 15),
("ID0010", "Ipad mini 6", 12500000, 15000000, "iPad", "../product/ID0002.jpg", 70, 30, 40),
("AP0010", "Airpods pro 2", 4100000, 6200000, "AirPods", "../product/AP0002.jpg", 90, 30, 60),
("AW0010", "Apple Watch Series 7", 7100000, 9200000, "Apple Watch", "../product/AW0002.jpg", 50, 20, 30),
("AV0010", "Apple Vision 2", 112000000, 142000000, "Apple Vision", "../product/AV0002.jpg", 70, 25, 45),
("AT0001", "AirTag", 990000, 1200000, "AirTag", "../product/AT0001.jpg", 50, 20, 30);

-- ID TỰ ĐỘNG HÓA ĐƠN -------------------------------------------------------------------------
DELIMITER $

-- Tạo hàm generate_bill_code
CREATE FUNCTION generate_bill_code(prefix_param VARCHAR(6)) RETURNS VARCHAR(9)
BEGIN
    DECLARE max_number INT;
    DECLARE new_code VARCHAR(9);
    
    SET max_number = (SELECT MAX(CAST(SUBSTRING(idBill, 7) AS UNSIGNED)) FROM BILL WHERE SUBSTRING(idBill, 1, 6) = prefix_param);
    
    IF max_number IS NULL THEN
        SET max_number = 0;
    END IF;
    
    SET new_code = CONCAT(prefix_param, LPAD(max_number + 1, 3, '0'));
    RETURN new_code;
END$$
DELIMITER ;




-- ID TỰ ĐỘNG SẢN PHẨM -------------------------------------------------------------------------
DELIMITER $$
CREATE FUNCTION generate_product_code(prefix_param VARCHAR(2)) RETURNS VARCHAR(6)
BEGIN
    DECLARE max_number INT;
    DECLARE new_code VARCHAR(10);
    
    -- Get the maximum number from the idProduct column with the corresponding prefix
    SET max_number = (SELECT MAX(CAST(SUBSTRING(idProduct, 3) AS UNSIGNED)) FROM PRODUCT WHERE SUBSTRING(idProduct, 1, 2) = prefix_param);
    
    -- If no maximum number exists, set max_number = 0
    IF max_number IS NULL THEN
        SET max_number = 0;
    END IF;
    
    -- Create a new code
    SET new_code = CONCAT(prefix_param, LPAD(max_number + 1, 4, '0'));
    
    RETURN new_code;
END$$
DELIMITER ;

-- THỐNG KÊ HÔM NAY -----------------------------------------------------------
DELIMITER //

CREATE PROCEDURE GetBillDetails()
BEGIN
    DECLARE current_date_prefix VARCHAR(7);
    
    -- Tạo tiền tố cho idBill từ ngày hiện tại (YYMMDD)
    SET current_date_prefix = DATE_FORMAT(CURDATE(), '%y%m%d');

    -- Truy vấn lấy các hóa đơn có idBill khớp với ngày hiện tại
    SELECT 
        b.idBill,
        COUNT(d.idBill) AS item,
        SUM(d.quantity) AS items,
        b.total,
        SUM(p.price * d.quantity - p.cost * d.quantity) AS profit,
        b.created
    FROM 
        BILL b
    JOIN 
        DETAIL d ON b.idBill = d.idBill
    JOIN 
        PRODUCT p ON d.idProduct = p.idProduct
    WHERE 
        b.idBill REGEXP CONCAT('^', current_date_prefix, '[0-9]{3}$')
    GROUP BY 
        b.idBill, b.total, b.created;
END //

DELIMITER ;

-- Gọi hàm lưu trữ để kiểm tra kết quả
-- CALL GetBillDetails();



-- THỐNG KÊ TÍCH LŨY ---------------------------------------------------------------------
DELIMITER //

CREATE PROCEDURE GetBillDetailsTime(IN startDate DATE, IN endDate DATE)
BEGIN
    -- Truy vấn lấy các hóa đơn trong khoảng thời gian từ startDate đến endDate
    SELECT 
        b.idBill,
        COUNT(d.idBill) AS item,
        SUM(d.quantity) AS items,
        b.total,
        SUM(p.price * d.quantity - p.cost * d.quantity) AS profit,
        b.created
    FROM 
        BILL b
    JOIN 
        DETAIL d ON b.idBill = d.idBill
    JOIN 
        PRODUCT p ON d.idProduct = p.idProduct
    WHERE 
        b.created BETWEEN startDate AND endDate
    GROUP BY 
        b.idBill, b.total, b.created;
END //

DELIMITER ;