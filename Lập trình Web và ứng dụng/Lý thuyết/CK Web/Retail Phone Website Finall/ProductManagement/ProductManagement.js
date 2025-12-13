// Category
document.querySelectorAll('.category_card').forEach(item => {
    item.addEventListener('click', event => {
        var categoryId = item.id; 
        var targetMidTitle = document.querySelector('.midTitle#' + categoryId);
        if (targetMidTitle) {
            var targetTop = targetMidTitle.getBoundingClientRect().top;
            window.scrollTo({
                top: window.scrollY + targetTop - 150,
                behavior: 'smooth'
            });
        }
    });
});


// Update Create New Product Modal Height
function updateProductContentMaxHeight() {
    var windowHeight = window.innerHeight;
    var newProductContentMaxHeight = Math.min(windowHeight - 144, 570); 
    document.querySelector('.create_product_content').style.maxHeight = newProductContentMaxHeight + 'px';
}
window.addEventListener('load', updateProductContentMaxHeight);
window.addEventListener('resize', updateProductContentMaxHeight);
var createProductContent = document.querySelector('.create_product_content');
var createProductHeader = document.querySelector('.create_product_header');
var createProductFooter = document.querySelector('.create_product_footer');
function updateProductContentHeight() {
    var windowHeight = window.innerHeight;
    var headerHeight = createProductHeader.offsetHeight;
    var footerHeight = createProductFooter.offsetHeight;
    var newProductContentHeight = windowHeight - headerHeight - footerHeight - 25;
    createProductContent.style.height = newProductContentHeight + 'px';
}
window.addEventListener('DOMContentLoaded', updateProductContentHeight);
window.addEventListener('resize', updateProductContentHeight);


// Create New Product Modal
var create_product_btn = document.getElementById('create_product_btn');
var create_product_modal = document.getElementById('create_product_modal');
var cancel = document.getElementById('cancel');
create_product_btn.addEventListener('click', function(){
    create_product_modal.style.display = 'block';
    document.body.style.overflow = "hidden";
})
cancel.addEventListener('click', function(){
    create_product_modal.style.display = 'none';
    document.body.style.overflow = "auto";
})
window.addEventListener('click', function(event){
    if(event.target === create_product_modal){
        create_product_modal.style.display = 'none';
        document.body.style.overflow = "auto";
    }
})  


// Change Product Information Modal
var product_edit = document.querySelectorAll('.product_edit');
var change_product_infor_modal = document.getElementById('change_product_infor_modal');
var cancel_change_product = document.getElementById('cancel_change_product');
product_edit.forEach(btn => {
    btn.addEventListener('click', function(){
        change_product_infor_modal.style.display = 'block';
        document.body.style.overflow = "hidden";
    });
});
cancel_change_product.addEventListener('click', function(){
    change_product_infor_modal.style.display = 'none';
    document.body.style.overflow = "auto";
})
window.addEventListener('click', function(event){
    if(event.target === change_product_infor_modal){
        change_product_infor_modal.style.display = 'none';
        document.body.style.overflow = "auto";
    }
})  


// Delete Product Confirmation
var product_delete = document.querySelectorAll('.product_delete');
var delete_product_confirmation_modal = document.getElementById('delete_product_confirmation_modal');
var cancel_delete_product = document.getElementById('cancel_delete_product');
product_delete.forEach(btn => {
    btn.addEventListener('click', function(){
        delete_product_confirmation_modal.style.display = 'block';
        document.body.style.overflow = "hidden";
    });
});

cancel_delete_product.addEventListener('click', function(){
    delete_product_confirmation_modal.style.display = 'none';
    document.body.style.overflow = "auto";
})

window.addEventListener('click', function(event){
    if(event.target === delete_product_confirmation_modal){
        delete_product_confirmation_modal.style.display = 'none';
        document.body.style.overflow = "auto";
    }
})  

// Page Load
$(document).ready(function() {
    $("#transaction_btn").on("click", function(event) {
        event.preventDefault(); 
        var pageUrl = "ProductManagement/Transaction.html";
        $.ajax({
            url: pageUrl,
            type: "GET",
            dataType: "html",
            success: function(response) {
                var newMainContent = $(response).filter("main");
                $("main").replaceWith(newMainContent);
                document.title = $(response).filter("title").text();
                $("script:not(#indexScript)").remove();
                var scriptUrl = pageUrl.replace('.html', '.js');
                if(scriptUrl != 'Index.js'){
                    loadScript(scriptUrl);
                }   
                
                // window.history.replaceState({ path: pageUrl }, '', pageUrl);
            },
            error: function(xhr, status, error) {
                console.error("Error loading page:", error);
            }
        });
        scrollToTop();
    });

    function loadScript(scriptUrl) {
        console.log("Loading script:", scriptUrl);
        $.getScript(scriptUrl)
            .done(function(script, textStatus) {
                console.log("Script loaded successfully:", scriptUrl);
            })
            .fail(function(jqxhr, settings, exception) {
                console.error("Failed to load script:", scriptUrl);
                console.error("Error:", exception);
            });
    }
});

function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}