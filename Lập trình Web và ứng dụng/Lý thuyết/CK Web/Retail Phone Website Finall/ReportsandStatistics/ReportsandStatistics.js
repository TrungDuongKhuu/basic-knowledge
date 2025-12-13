var labels = ['2024-05-11', '2024-05-12', '2024-05-13', '2024-05-14', '2024-05-15', '2024-05-16', '2024-05-17'];
var data = {
    labels: labels,
    datasets: [{
        label: 'Tổng giá tiền (VND)',
        data: [1200000, 1500000, 1300000, 1600000, 1700000, 1400000, 1800000],
        backgroundColor: [
            'rgba(192, 192, 192, 0.2)',
            'rgba(192, 192, 192, 0.2)',
            'rgba(192, 192, 192, 0.2)',
            'rgba(75, 192, 192, 0.2)',
            'rgba(192, 192, 192, 0.2)',
            'rgba(192, 192, 192, 0.2)',
            'rgba(192, 192, 192, 0.2)'
        ],
        borderColor: [
            'rgba(192, 192, 192, 1)',
            'rgba(192, 192, 192, 1)',
            'rgba(192, 192, 192, 1)',
            'rgba(75, 192, 192, 1)',
            'rgba(192, 192, 192, 1)',
            'rgba(192, 192, 192, 1)',
            'rgba(192, 192, 192, 1)'
        ],
        borderWidth: 1
    }]
};

var config = {
    type: 'bar',
    data: data,
    options: {
        scales: {
            y: {
                beginAtZero: true
            }
        }
    }
};

var dayChart = new Chart(
    document.getElementById('dayChart'),
    config
);

// Page Load
$(document).ready(function() {
    $("#view_by_month").on("click", function(event) {
        event.preventDefault(); 
        var pageUrl = "ReportsandStatistics/ReportsandStatisticsByMonth.html";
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