// const API_BASE_URL = 'http://127.0.0.1:8000';

// This allows the frontend to talk to the API regardless of the host
const API_BASE_URL = window.location.hostname === 'localhost'
    ? 'http://localhost:8001'
    : `http://${window.location.hostname}:8001`;



let artistsChartInstance = null;
let devicesChartInstance = null;
let globalArtistsData = [];
let globalGeoData = [];
let currentLimit = 3;

// Rich color palette for charts
const colors = [
    '#1db954', '#ff73a8', '#ffb84d', '#509bf5',
    '#af2896', '#e8115b', '#1ed760', '#8c1932',
    '#006450', '#b3b3b3'
];

document.addEventListener('DOMContentLoaded', () => {
    checkApiStatus();
    fetchData();
    setupEventListeners();
});

Chart.defaults.color = '#b3b3b3';
Chart.defaults.font.family = '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto';

function setupEventListeners() {
    const buttons = document.querySelectorAll('.filter-btn');
    buttons.forEach(btn => {
        btn.addEventListener('click', (e) => {
            // Update active state
            buttons.forEach(b => b.classList.remove('active'));
            e.target.classList.add('active');

            // Update limit and re-render
            currentLimit = parseInt(e.target.dataset.limit);
            renderArtistsChart();
        });
    });

    const searchInput = document.getElementById('searchCountry');
    searchInput.addEventListener('input', (e) => {
        const searchTerm = e.target.value.toLowerCase();
        renderGeoTable(searchTerm);
    });
}

async function checkApiStatus() {
    const statusEl = document.getElementById('api-status');
    try {
        const response = await fetch(`${API_BASE_URL}/`);
        if (response.ok) {
            statusEl.textContent = 'API Online';
            statusEl.className = 'status online';
        }
    } catch (error) {
        statusEl.textContent = 'API Offline';
        statusEl.className = 'status offline';
    }
}

async function fetchData() {
    try {
        // Fetch all data in parallel
        const [artistsRes, devicesRes, geoRes] = await Promise.all([
            fetch(`${API_BASE_URL}/metrics/top-artists`),
            fetch(`${API_BASE_URL}/metrics/devices`),
            fetch(`${API_BASE_URL}/metrics/geographic`)
        ]);

        globalArtistsData = await artistsRes.json();
        const devicesData = await devicesRes.json();
        globalGeoData = await geoRes.json();

        renderArtistsChart();
        renderDevicesChart(devicesData);
        renderGeoTable();
    } catch (error) {
        console.error('Error fetching data:', error);
    }
}

function renderArtistsChart() {
    // Apply the limit filter
    const displayData = globalArtistsData.slice(0, currentLimit);

    const labels = displayData.map(item => item.artist_name);
    const values = displayData.map(item => item.total_listen_time_seconds);
    const backgroundColors = labels.map((_, index) => colors[index % colors.length]);

    const ctx = document.getElementById('artistsChart').getContext('2d');

    if (artistsChartInstance) {
        artistsChartInstance.destroy();
    }

    artistsChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Total Listen Time (Seconds)',
                data: values,
                backgroundColor: backgroundColors,
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: { beginAtZero: true, grid: { color: '#333333' } },
                x: { grid: { display: false } }
            },
            plugins: {
                legend: { display: false }
            }
        }
    });
}

function renderDevicesChart(data) {
    const labels = data.map(item => item.device_type.toUpperCase());
    const values = data.map(item => item.usage_percentage);
    const backgroundColors = labels.map((_, index) => colors[index % colors.length]);

    const ctx = document.getElementById('devicesChart').getContext('2d');

    if (devicesChartInstance) {
        devicesChartInstance.destroy();
    }

    devicesChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: values,
                backgroundColor: backgroundColors,
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: 'right' }
            },
            cutout: '70%'
        }
    });
}

function renderGeoTable(searchTerm = '') {
    const tbody = document.getElementById('geoTableBody');
    tbody.innerHTML = '';

    // Apply search filter
    const filteredData = globalGeoData.filter(row =>
        row.country.toLowerCase().includes(searchTerm)
    );

    filteredData.forEach(row => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td><strong>${row.country}</strong></td>
            <td>${row.unique_users.toLocaleString()}</td>
            <td>${row.total_streams.toLocaleString()}</td>
            <td>${row.avg_listen_duration}s</td>
        `;
        tbody.appendChild(tr);
    });
}