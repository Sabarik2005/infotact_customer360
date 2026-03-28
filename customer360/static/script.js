const ctx = document.getElementById('mainChart');
const pie = document.getElementById('pieChart');

let mainChart = new Chart(ctx, {
    type: 'bar',
    data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May'],
        datasets: [{
            label: 'Sales Trend',
            data: [12000, 19000, 15000, 22000, 28000]
        }]
    }
});

let pieChart = new Chart(pie, {
    type: 'pie',
    data: {
        labels: ['Whales', 'Regular', 'Churn'],
        datasets: [{
            data: [20, 60, 20]
        }]
    }
});

document.getElementById("analysisSelect").addEventListener("change", function() {
    let value = this.value;

    if (value === "sales") {
        mainChart.data.labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May'];
        mainChart.data.datasets[0].label = 'Sales Trend';
        mainChart.data.datasets[0].data = [12000, 19000, 15000, 22000, 28000];
    }

    if (value === "region") {
        mainChart.data.labels = ['North', 'South', 'East', 'West'];
        mainChart.data.datasets[0].label = 'Revenue by Region';
        mainChart.data.datasets[0].data = [45000, 38000, 42000, 30000];
    }

    if (value === "segment") {
        mainChart.data.labels = ['Whales', 'Regular', 'Churn'];
        mainChart.data.datasets[0].label = 'Customer Segments';
        mainChart.data.datasets[0].data = [20, 60, 20];
    }

    if (value === "products") {
        mainChart.data.labels = ['Laptop', 'Mobile', 'Shoes', 'Bag'];
        mainChart.data.datasets[0].label = 'Top Products';
        mainChart.data.datasets[0].data = [35, 50, 25, 30];
    }

    mainChart.update();
});