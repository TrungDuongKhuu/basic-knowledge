import * as JS from '../main/mainJS.js';
document.addEventListener('DOMContentLoaded', function() {
    JS.checkSession(function() {});
})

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
