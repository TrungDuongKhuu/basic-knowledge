import * as JS from '../main/mainJS.js';
/////////////////////////////////////////////////////////////////////////////
document.addEventListener('DOMContentLoaded', loadProduct)

///////////////////////////////////////////////////////////////////////

function loadProduct() {
    JS.connectToPHP("../ProductManagement/product.php","process=load", function(xhr) {
        var response = JSON.parse(xhr.responseText);

        for (var i = 0; i < response.length; i++) {
            var product = response[i];
            createItem(product.idProduct, product.nameProduct, product.cost, product.price, product.category, product.img);
        }
    })
}

function createItem(id, name, cost, price, type, img) {   
    // Tạo một div mới
    var newItem = document.createElement('div');
    newItem.classList.add('product_box', 'contain2');
    newItem.id = "box_" + id;

    //Mã hóa
    cost = btoa(cost)
    price = btoa(price)

    // Tạo nội dung của phần tử
    newItem.innerHTML = `
        <div class="product_name" id="product_name_${id}">${name}</div>
        <img src="${img}" alt="">
        <div class="number_code">${atob(price)}</div>
        <div class="product_detail">
            <div class="product_code manager">
                <img id="barcode-${id}" class="barcode" src="" alt="">
            </div>
            <div class="product_edit_delete manager">
            <button id="btn_edit_${id}" class="product_edit" data-id="${id}" data-name="${name}" data-cost="${cost}" data-price="${price}" data-type="${type}" data-img="${img}">Sửa</button>
            <button id="btn_delete_${id}" class="product_delete" data-id="${id}">Xóa</button>
            </div>
        </div>
    `;
    // Chèn phần tử mới vào phần tử cha đã được xác định
    document.getElementById('product_list').appendChild(newItem); 
    

    // Tạo mã vạch và đặt vào phần tử chứa mã vạch
    createBarcode(id, "barcode-" + id);
}

function createBarcode(id, barcode) {
    var container = document.getElementById(barcode);

    // Đặt kích thước của phần tử chứa mã vạch
    JsBarcode(container, id, {
        format: "CODE128",
        displayValue: false,
        fontSize: 24,
        textMargin: 10
    });
}

// Tìm kiếm sử dụng AJAX
// Thêm sự kiện lắng nghe cho ô nhập để gọi hàm tìm kiếm khi người dùng nhập
document.querySelector('.search_btn input').addEventListener('input', function() {
    var keyword = this.value.trim(); // Lấy từ khóa tìm kiếm và loại bỏ khoảng trắng ở đầu và cuối
    searchProduct(keyword);
});

// Hàm thực hiện tìm kiếm sản phẩm
function searchProduct(keyword) {
    // Gửi yêu cầu AJAX bằng XMLHttpRequest
    var xhr = new XMLHttpRequest();
    xhr.open('POST', '../ProductManagement/search.php', true); // Đường dẫn đến tệp xử lý tìm kiếm
    xhr.setRequestHeader('Content-type', 'application/x-www-form-urlencoded');
    xhr.onreadystatechange = function() {
        if (xhr.readyState == XMLHttpRequest.DONE) {
            if (xhr.status == 200) {
                var response = JSON.parse(xhr.responseText);
                updateProductList(response);
            } else {
                console.error('Có lỗi xảy ra: ' + xhr.status);
            }
        }
    };
    xhr.send('keyword=' + encodeURIComponent(keyword)); // Gửi từ khóa tìm kiếm
}

// Hàm cập nhật danh sách sản phẩm sau khi tìm kiếm
function updateProductList(products) {
    var productList = document.getElementById('product_list');
    productList.innerHTML = ''; // Xóa nội dung danh sách sản phẩm hiện có

    if (products.length === 0) {
        productList.innerHTML = '<div class="no_result">Không tìm thấy sản phẩm nào.</div>';
        return;
    }

    for (var i = 0; i < products.length; i++) {
        var product = products[i];
        createItem(product.idProduct, product.nameProduct, product.cost, product.price, product.category, product.img);
    }
}

// Infinity scroll bar
document.addEventListener('DOMContentLoaded', function() {
    var page = 1; // Khởi tạo trang đầu tiên
    var loading = false; // Trạng thái tải dữ liệu
    loadProduct(page); // Tải dữ liệu cho trang đầu tiên

    // Sự kiện cuộn trang
    window.addEventListener('scroll', function() {
        // Kiểm tra nếu phần tử với id "scroll-end" tồn tại
        if (document.getElementById("scroll-end")) {
            return; // Dừng lại nếu phần tử tồn tại
        }

        // Kiểm tra nếu người dùng cuộn đến cuối trang và không đang trong trạng thái tải dữ liệu
        if ((window.innerHeight + window.scrollY) >= document.body.offsetHeight - 100 && !loading) {
            loading = true;
            page++;
            loadProduct(page); // Tải thêm dữ liệu khi cuộn đến cuối trang
        }
    });

    function loadProduct(page) {
        var xhr = new XMLHttpRequest();
        xhr.open('POST', '../ProductManagement/load_more.php', true);
        xhr.setRequestHeader('Content-type', 'application/x-www-form-urlencoded');
        xhr.onreadystatechange = function() {
            if (xhr.readyState == XMLHttpRequest.DONE) {
                if (xhr.status == 200) {
                    var response = JSON.parse(xhr.responseText);
                    updateProductList(response);
                    loading = false;
                } else {
                    console.error('Có lỗi xảy ra: ' + xhr.status);
                    loading = false;
                }
            }
        };
        xhr.send('page=' + page);
        document.getElementById('loader').style.display = 'block';
    }

    function updateProductList(products) {
        var productList = document.getElementById('product_list');
        document.getElementById('loader').style.display = 'none';

        if (products.length === 0) {
            // Thêm phần tử với id "scroll-end" nếu không còn sản phẩm nào để hiển thị
            if (!document.getElementById("scroll-end")) {
                var endMessage = document.createElement('div');
                endMessage.id = "scroll-end";
                endMessage.classList.add('no_result');
                endMessage.textContent = 'Không còn sản phẩm nào để hiển thị.';
                document.getElementById("ender").appendChild(endMessage);
            }
            return;
        }

        for (var i = 0; i < products.length; i++) {
            var product = products[i];
            createItem(product.idProduct, product.nameProduct, product.cost, product.price, product.category, product.img);
        }
    }

    function createItem(id, name, cost, price, type, img) {   
        // Tạo một div mới
        var newItem = document.createElement('div');
        newItem.classList.add('product_box', 'contain2');
        newItem.id = "box_" + id;

        // Mã hóa
        cost = btoa(cost);
        price = btoa(price);

        // Tạo nội dung của phần tử
        newItem.innerHTML = `
            <div class="product_name" id="product_name_${id}">${name}</div>
            <img src="${img}" alt="">
            <div class="number_code">${atob(price)}</div>
            <div class="product_detail">
                <div class="product_code manager">
                    <img id="barcode-${id}" class="barcode" src="" alt="">
                </div>
                <div class="product_edit_delete manager">
                    <button id="btn_edit_${id}" class="product_edit" data-id="${id}" data-name="${name}" data-cost="${cost}" data-price="${price}" data-type="${type}" data-img="${img}">Sửa</button>
                    <button id="btn_delete_${id}" class="product_delete" data-id="${id}">Xóa</button>
                </div>
            </div>
        `;
        // Chèn phần tử mới vào phần tử cha đã được xác định
        document.getElementById('product_list').appendChild(newItem); 
        
        // Tạo mã vạch và đặt vào phần tử chứa mã vạch
        createBarcode(id, "barcode-" + id);
    }

    function createBarcode(id, barcode) {
        var container = document.getElementById(barcode);

        // Đặt kích thước của phần tử chứa mã vạch
        JsBarcode(container, id, {
            format: "CODE128",
            displayValue: false,
            fontSize: 24,
            textMargin: 10
        });
    }
});
