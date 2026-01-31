// Load dropdown options on page load
document.addEventListener('DOMContentLoaded', async () => {
    await loadDropdownOptions();
});

async function loadDropdownOptions() {
    try {
        // Load districts
        const districtsRes = await fetch('/api/districts');
        const districts = await districtsRes.json();
        populateSelect('district', districts);

        // Load crops
        const cropsRes = await fetch('/api/crops');
        const crops = await cropsRes.json();
        populateSelect('crop', crops);

        // Load soil colors
        const soilColorsRes = await fetch('/api/soil-colors');
        const soilColors = await soilColorsRes.json();
        populateSelect('soil_color', soilColors);
    } catch (error) {
        console.error('Error loading dropdown options:', error);
        showError('Failed to load form options. Please refresh the page.');
    }
}

function populateSelect(selectId, options) {
    const select = document.getElementById(selectId);
    select.innerHTML = '<option value="">Select...</option>';
    options.forEach(option => {
        const optionElement = document.createElement('option');
        optionElement.value = option;
        optionElement.textContent = option;
        select.appendChild(optionElement);
    });
}

// Handle form submission
document.getElementById('fertilizerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const submitBtn = document.getElementById('submitBtn');
    const btnText = submitBtn.querySelector('.btn-text');
    const btnLoader = submitBtn.querySelector('.btn-loader');
    
    // Hide previous results
    document.getElementById('result').style.display = 'none';
    document.getElementById('error').style.display = 'none';
    
    // Show loading state
    submitBtn.disabled = true;
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline';
    
    // Collect form data
    const formData = {
        district: document.getElementById('district').value,
        soil_color: document.getElementById('soil_color').value,
        nitrogen: document.getElementById('nitrogen').value,
        phosphorus: document.getElementById('phosphorus').value,
        potassium: document.getElementById('potassium').value,
        ph: document.getElementById('ph').value,
        rainfall: document.getElementById('rainfall').value,
        temperature: document.getElementById('temperature').value,
        crop: document.getElementById('crop').value
    };
    
    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            showResult(data);
        } else {
            showError(data.error || 'An error occurred while getting the recommendation.');
        }
    } catch (error) {
        showError('Network error. Please check your connection and try again.');
    } finally {
        // Reset button state
        submitBtn.disabled = false;
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
});

function showResult(data) {
    const resultContainer = document.getElementById('result');
    const fertilizerName = document.getElementById('fertilizerName');
    const confidenceBadge = document.getElementById('confidenceBadge');
    const infoLink = document.getElementById('infoLink');
    
    fertilizerName.textContent = data.fertilizer;
    confidenceBadge.textContent = `Confidence: ${data.confidence}`;
    
    if (data.link) {
        infoLink.href = data.link;
        infoLink.style.display = 'inline-block';
    } else {
        infoLink.style.display = 'none';
    }
    
    resultContainer.style.display = 'block';
    
    // Scroll to result
    resultContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showError(message) {
    const errorContainer = document.getElementById('error');
    const errorMessage = document.getElementById('errorMessage');
    
    errorMessage.textContent = message;
    errorContainer.style.display = 'block';
    
    // Scroll to error
    errorContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

