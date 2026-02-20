const fs = require('fs');
const https = require('https');

const url = 'https://opensky-network.org/api/states/all';
const outputFile = '/data/shared/flights.json';

console.log(`Fetching data from ${url}...`);

https.get(url, (res) => {
    let data = '';

    res.on('data', (chunk) => {
        data += chunk;
    });

    res.on('end', () => {
        try {
            console.log('Data received. Parsing JSON...');
            const json = JSON.parse(data);

            if (!json.states) {
                console.error('Error: No states found in response.');
                process.exit(1);
            }

            const cleanData = {
                timestamp: new Date().toISOString(),
                flights: json.states.slice(0, 100).map(f => ({
                    icao24: f[0],
                    callsign: f[1] ? f[1].trim() : '',
                    origin_country: f[2],
                    lon: f[5],
                    lat: f[6],
                    alt: f[7],
                    velocity: f[9],
                    true_track: f[10],
                    on_ground: f[8]
                })).filter(f => f.lat && f.lon) // Ensure valid coordinates
            };

            console.log(`Saving ${cleanData.flights.length} flights to ${outputFile}...`);
            fs.writeFileSync(outputFile, JSON.stringify(cleanData, null, 2));
            console.log('Success!');

        } catch (e) {
            console.error('Error parsing JSON:', e.message);
            process.exit(1);
        }
    });

}).on('error', (err) => {
    console.error('Error fetching data:', err.message);
    process.exit(1);
});
