// Function to simulate fetching data from the backend
async function fetchSensorData() {
    // In a real application, you would make an API call here, e.g.,
    // const response = await fetch('http://your-backend-url/data');
    // const data = await response.json();
    // For this example, we'll use a hardcoded sample from your backend structure.

    const sampleData = {
        "motor_temp_c": 85.0,
        "battery_voltage_v": 38.5,
        "vibration_ms2": 5.9
    };

    return sampleData;
}

// Function to determine sensor status based on value
function getSensorStatus(name, value) {
    if (name === "motor_temp_c") {
        if (value > 80) return "critical";
        if (value > 65) return "warning";
    } else if (name === "battery_voltage_v") {
        if (value < 40) return "critical";
        if (value < 45) return "warning";
    } else if (name === "vibration_ms2") {
        if (value > 5.0) return "critical";
        if (value > 2.5) return "warning";
    }
    return "good";
}

// Function to update the UI
function updateUI(data) {
    const container = document.getElementById('sensor-container');
    container.innerHTML = ''; // Clear previous content

    for (const [key, value] of Object.entries(data)) {
        const status = getSensorStatus(key, value);
        const nameTag = key.replace(/_/g, ' ').toUpperCase();

        const box = document.createElement('div');
        box.className = `sensor-box status-${status}`;
        
        box.innerHTML = `
            <div class="sensor-name">${nameTag}</div>
            <div class="sensor-value">${value.toFixed(2)}</div>
        `;
        
        container.appendChild(box);
    }
}

// Main function to fetch data and update UI periodically
async function main() {
    console.log("Fetching sensor data and updating UI...");
    const sensorData = await fetchSensorData();
    updateUI(sensorData);

    // Optional: Update every few seconds to simulate real-time data
    // setInterval(async () => {
    //     const newData = await fetchSensorData();
    //     updateUI(newData);
    // }, 5000);
}

// Run the main function
main();