function generateSampleData() {
    var data = [];
    for (let i = 1; i <= 31; i++) {
        data.push(Math.floor(Math.random() * 1000000) + 500000); 
    }
    return data;
}

function generateLabels(month) {
    var labels = [];
    for (let i = 1; i <= 31; i++) {
        labels.push(`${month}-${i.toString().padStart(2, '0')}`);
    }
    return labels;
}

var currentMonth = '2024-05';
var labels = generateLabels(currentMonth);
var data = generateSampleData();

var chartData = {
    labels: labels,
    datasets: [{
        label: 'Doanh thu (VND)',
        data: data,
        backgroundColor: 'rgba(75, 192, 192, 0.2)',
        borderColor: 'rgba(75, 192, 192, 1)',
        borderWidth: 1
    }]
};

var config = {
    type: 'bar', 
    data: chartData,
    options: {
        indexAxis: 'y', 
        plugins: {
            legend: {
                labels: {
                    color: 'red' 
                }
            }
        },
        scales: {
            x: {
                beginAtZero: true
            }
        }
    }
};

var monthChart = new Chart(
    document.getElementById('monthChart'),
    config
);

document.getElementById('select_month_chart').addEventListener('change', function() {
    var selectedMonth = this.value;

    var newLabels = generateLabels(selectedMonth);
    var newData = generateSampleData();

    monthChart.data.labels = newLabels;
    monthChart.data.datasets[0].data = newData;
    monthChart.update();
});

// Page Load
$(document).ready(function() {
    $("#view_by_day").on("click", function(event) {
        event.preventDefault(); 
        var pageUrl = "ReportsandStatistics/ReportsandStatistics.html";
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