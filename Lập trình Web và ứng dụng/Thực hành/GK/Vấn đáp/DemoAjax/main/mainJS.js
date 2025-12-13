//Kết nối tới PHP
export function connectToPHP(path, data, callback) {
    var xhr = new XMLHttpRequest();
    
    xhr.open("POST", path);
    xhr.setRequestHeader("Content-type", "application/x-www-form-urlencoded");
    
    //Kết nối thành công
    xhr.onload = function () {
        callback(xhr);
    };

    //Kết nối lỗi
    xhr.onerror = function () {
        console.error('Yêu cầu lỗi. Status: ' + xhr.status);
        alert('Hệ thống đang gặp sự cố, vui lòng quay lại sau...');
    };

    xhr.send(data);
}

