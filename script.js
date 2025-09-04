// Function to calculate distance between two coordinates
function getDistance(lat1, lon1, lat2, lon2) {
    const R = 6371e3; // meters
    const φ1 = lat1 * Math.PI/180; // φ in radians
    const φ2 = lat2 * Math.PI/180; // φ in radians
    const Δφ = (lat2-lat1) * Math.PI/180; // in radians
    const Δλ = (lon2-lon1) * Math.PI/180; // in radians

    const a = Math.sin(Δφ/2) * Math.sin(Δφ/2) +
              Math.cos(φ1) * Math.cos(φ2) *
              Math.sin(Δλ/2) * Math.sin(Δλ/2);
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));

    return R * c; // in meters
}

// Function to get the user's live location
function getLiveLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.watchPosition(position => {
            const lat = position.coords.latitude;
            const lon = position.coords.longitude;
            document.getElementById('status').innerText = `Your live location: Latitude: ${lat}, Longitude: ${lon}`;
        }, () => {
            document.getElementById('status').innerText = "Unable to retrieve your location.";
        });
    } else {
        document.getElementById('status').innerText = "Geolocation is not supported by this browser.";
    }
}

// Start tracking the live location
getLiveLocation();