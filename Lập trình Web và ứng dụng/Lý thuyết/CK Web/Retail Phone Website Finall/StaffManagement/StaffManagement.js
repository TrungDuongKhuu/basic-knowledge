// Create Sale Account Modal
function createAccountModal(){
    var create_account_btn = document.getElementById('create_account_btn');
    var create_account_modal = document.getElementById('create_account_modal');
    var cancel = document.getElementById('cancel');
    create_account_btn.addEventListener('click', function(){
        create_account_modal.style.display = 'block';
        document.body.style.overflow = "hidden";
    })
    cancel.addEventListener('click', function(){
        create_account_modal.style.display = 'none';
        document.body.style.overflow = "auto";
    })
    window.addEventListener('click', function(event){
        if(event.target === create_account_modal){
            create_account_modal.style.display = 'none';
            document.body.style.overflow = "auto";
        }
    }) 
} 
createAccountModal();


// Resize Create Sale Account Modal
function updateContentMaxHeight() {
    var windowHeight = window.innerHeight;
    var newContentMaxHeight = Math.min(windowHeight - 144, 570); 
    document.querySelector('.create_account_content').style.maxHeight = newContentMaxHeight + 'px';
}
window.addEventListener('load', updateContentMaxHeight);
window.addEventListener('resize', updateContentMaxHeight);
var createAccountContent = document.querySelector('.create_account_content');
var createAccountHeader = document.querySelector('.create_account_header');
var createAccountFooter = document.querySelector('.create_account_footer');
function updateContentHeight() {
    var windowHeight = window.innerHeight;
    var headerHeight = createAccountHeader.offsetHeight;
    var footerHeight = createAccountFooter.offsetHeight;
    var newContentHeight = windowHeight - headerHeight - footerHeight - 25;
    createAccountContent.style.height = newContentHeight + 'px';
}
window.addEventListener('DOMContentLoaded', updateContentHeight);
window.addEventListener('resize', updateContentHeight);


// Delete Account Confirmation
function deleteAccountConfirmation(){
    var delete_account_btn = document.querySelectorAll('.delete_account_btn');
    var delete_account_confirmation_modal = document.getElementById('delete_account_confirmation_modal');
    var cancel_delete_account = document.getElementById('cancel_delete_account');
    delete_account_btn.forEach(btn => {
        btn.addEventListener('click', function(){
            delete_account_confirmation_modal.style.display = 'block';
            document.body.style.overflow = "hidden";
        });
    });
    cancel_delete_account.addEventListener('click', function(){
        delete_account_confirmation_modal.style.display = 'none';
        document.body.style.overflow = "auto";
    })
    window.addEventListener('click', function(event){
        if(event.target === delete_account_confirmation_modal){
            delete_account_confirmation_modal.style.display = 'none';
            document.body.style.overflow = "auto";
        }
    })  
}
deleteAccountConfirmation();


// Page Load
$(document).ready(function() {
    $(".edit_btn").on("click", function(event) {
        event.preventDefault(); 
        var pageUrl = "StaffManagement/Profile.html";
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