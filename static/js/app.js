// Cache for offline functionality
const CACHE_NAME = 'crop-advisor-v1';

// Register service worker for offline capability
if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/static/sw.js')
        .then(reg => console.log('Service Worker registered'))
        .catch(err => console.error('Service Worker registration failed:', err));
}

// Form submission handler
document.getElementById('cropForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Get form data
    const formData = {
        ph: parseFloat(document.getElementById('ph').value),
        temperature: parseFloat(document.getElementById('temperature').value),
        rainfall: parseFloat(document.getElementById('rainfall').value),
        humidity: parseFloat(document.getElementById('humidity').value),
        nitrogen: parseFloat(document.getElementById('nitrogen').value),
        phosphorus: parseFloat(document.getElementById('phosphorus').value),
        potassium: parseFloat(document.getElementById('potassium').value)
    };
    
    // Show loader
    showLoader(true);
    
    try {
        // Make API call
        const response = await fetch('/api/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            displayRecommendations(data.recommendations);
        } else {
            showError('Failed to get recommendations');
        }
    } catch (error) {
        console.error('Error:', error);
        showError('Network error. Please check your connection.');
    } finally {
        showLoader(false);
    }
});

// Display recommendations
function displayRecommendations(recommendations) {
    const resultsDiv = document.getElementById('results');
    const cardsDiv = document.getElementById('recommendationCards');
    
    // Clear previous results
    cardsDiv.innerHTML = '';
    
    // Create cards for each recommendation
    recommendations.forEach((crop, index) => {
        const card = createCropCard(crop, index);
        cardsDiv.appendChild(card);
    });
    
    // Show results
    resultsDiv.style.display = 'block';
    
    // Scroll to results
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

// Create crop recommendation card
function createCropCard(crop, index) {
    const card = document.createElement('div');
    card.className = 'crop-card';
    
    // Different gradient colors for each card
    const gradients = [
        'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
        'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)'
    ];
    
    card.style.background = gradients[index % gradients.length];
    
    card.innerHTML = `
        <h3>${crop.crop_name}</h3>
        <div class="crop-confidence">${(crop.confidence * 100).toFixed(1)}%</div>
        <div class="crop-details">
            <div class="detail-item">
                <span class="detail-label">Season:</span>
                <span class="detail-value">${crop.season}</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Duration:</span>
                <span class="detail-value">${crop.duration_days} days</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Expected Yield:</span>
                <span class="detail-value">${crop.expected_yield} kg/ha</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Market Price:</span>
                <span class="detail-value">₹${crop.market_price}/quintal</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Water Need:</span>
                <span class="detail-value">${crop.water_requirement}</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Sustainability:</span>
                <span class="detail-value">${crop.sustainability_score}/10</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Profit Margin:</span>
                <span class="detail-value">${crop.profit_margin}</span>
            </div>
        </div>
    `;
    
    return card;
}

// Load mock data for testing
function loadMockData() {
    document.getElementById('ph').value = 6.2;
    document.getElementById('temperature').value = 28;
    document.getElementById('rainfall').value = 1200;
    document.getElementById('humidity').value = 65;
    document.getElementById('nitrogen').value = 100;
    document.getElementById('phosphorus').value = 50;
    document.getElementById('potassium').value = 40;
}

// Fetch weather data
async function fetchWeatherData() {
    try {
        const response = await fetch('/api/weather/mock');
        const data = await response.json();
        displayInfoCard('Weather Information', formatWeatherData(data));
    } catch (error) {
        showError('Failed to fetch weather data');
    }
}

// Fetch soil data
async function fetchSoilData() {
    try {
        const response = await fetch('/api/soil/mock');
        const data = await response.json();
        displayInfoCard('Soil Information', formatSoilData(data));
        
        // Auto-fill form with soil data
        document.getElementById('ph').value = data.ph;
        document.getElementById('nitrogen').value = data.nitrogen;
        document.getElementById('phosphorus').value = data.phosphorus;
        document.getElementById('potassium').value = data.potassium;
    } catch (error) {
        showError('Failed to fetch soil data');
    }
}

// Fetch market prices
async function fetchMarketPrices() {
    try {
        const response = await fetch('/api/market/mock');
        const data = await response.json();
        displayInfoCard('Market Prices', formatMarketData(data));
    } catch (error) {
        showError('Failed to fetch market prices');
    }
}

// Format weather data for display
function formatWeatherData(data) {
    return `
        <p><strong>Location:</strong> ${data.location}</p>
        <p><strong>Temperature:</strong> ${data.temperature}°C</p>
        <p><strong>Humidity:</strong> ${data.humidity}%</p>
        <p><strong>Rainfall Forecast:</strong> ${data.rainfall_forecast}mm</p>
        <p><strong>Season:</strong> ${data.season}</p>
    `;
}

// Format soil data for display
function formatSoilData(data) {
    return `
        <p><strong>Location:</strong> ${data.location}</p>
        <p><strong>Soil Type:</strong> ${data.soil_type}</p>
        <p><strong>pH:</strong> ${data.ph}</p>
        <p><strong>Nitrogen:</strong> ${data.nitrogen} kg/ha</p>
        <p><strong>Phosphorus:</strong> ${data.phosphorus} kg/ha</p>
        <p><strong>Potassium:</strong> ${data.potassium} kg/ha</p>
        <p><strong>Organic Carbon:</strong> ${data.organic_carbon}%</p>
        <p><strong>Last Tested:</strong> ${data.last_tested}</p>
    `;
}

// Format market data for display
function formatMarketData(data) {
    let html = `
        <p><strong>Location:</strong> ${data.location}</p>
        <p><strong>Date:</strong> ${data.date}</p>
        <table style="width: 100%; margin-top: 10px;">
            <tr>
                <th style="text-align: left;">Crop</th>
                <th style="text-align: right;">Price (₹/quintal)</th>
                <th style="text-align: right;">Trend</th>
            </tr>
    `;
    
    data.prices.forEach(item => {
        const trendIcon = item.trend === 'rising' ? '📈' : 
                         item.trend === 'falling' ? '📉' : '➡️';
        html += `
            <tr>
                <td>${item.crop}</td>
                <td style="text-align: right;">₹${item.price_per_quintal}</td>
                <td style="text-align: right;">${trendIcon}</td>
            </tr>
        `;
    });
    
    html += '</table>';
    return html;
}

// Display info card
function displayInfoCard(title, content) {
    const infoCards = document.getElementById('infoCards');
    
    // Create card element
    const card = document.createElement('div');
    card.className = 'info-card';
    card.innerHTML = `
        <h3>${title}</h3>
        <div class="info-content">${content}</div>
    `;
    
    // Clear previous cards and add new one
    infoCards.innerHTML = '';
    infoCards.appendChild(card);
    
    // Scroll to card
    card.scrollIntoView({ behavior: 'smooth' });
}

// Show/hide loader
function showLoader(show) {
    const loader = document.getElementById('loader');
    loader.style.display = show ? 'block' : 'none';
}

// Show error message
function showError(message) {
    alert(message);
}

// Save data to localStorage for offline use
function saveToLocalStorage(key, data) {
    try {
        localStorage.setItem(key, JSON.stringify(data));
    } catch (e) {
        console.error('Failed to save to localStorage:', e);
    }
}

// Load data from localStorage
function loadFromLocalStorage(key) {
    try {
        const data = localStorage.getItem(key);
        return data ? JSON.parse(data) : null;
    } catch (e) {
        console.error('Failed to load from localStorage:', e);
        return null;
    }
}
