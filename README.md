# Ghost Bus Detector

A real-time web application that monitors NYC MTA bus positions and detects "ghost buses" – buses that report GPS locations but lack corresponding trip updates, indicating potential anomalies or erroneous data.

## Features

- **Real-time Bus Tracking**: Displays live bus positions on an interactive map using data from MTA's GTFS-RT feeds
- **Ghost Bus Detection**: Identifies buses without valid trip updates using anomaly detection algorithms
- **WebSocket Updates**: Real-time data streaming to the frontend every 5 seconds
- **Dashboard**: Shows counts of total, healthy, and ghost buses with connection status
- **Dark/Light Theme**: Toggle between themes for better visibility
- **Responsive Design**: Works on desktop and mobile devices

## Tech Stack

### Backend
- **Python** with **Flask** and **Flask-SocketIO** for real-time communication
- **PostgreSQL** for data storage
- **AsyncPG** for asynchronous database operations
- **GTFS-RT Bindings** for parsing MTA transit data
- **AIOHTTP** for fetching real-time feeds

### Frontend
- **React** for the user interface
- **Leaflet** and **React-Leaflet** for interactive maps
- **Socket.IO Client** for real-time WebSocket connections
- **Axios** for HTTP requests

## Prerequisites

- Python 3.8+
- Node.js 14+
- PostgreSQL database
- MTA API Key (get one from [MTA Developer Resources](https://api.mta.info/))

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/ghost-bus-detector.git
   cd ghost-bus-detector
   ```

2. **Set up PostgreSQL database:**
   ```sql
   CREATE DATABASE ghostbus;
   ```
   Update the database credentials in `backend/app.py` if needed.

3. **Backend Setup:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
   Update the `MTA_KEY` in `backend/ingestion.py` with your MTA API key.

4. **Frontend Setup:**
   ```bash
   cd ../frontend
   npm install
   ```

## Usage

1. **Start the data ingestion (in a separate terminal):**
   ```bash
   cd backend
   python ingestion.py
   ```
   This will start fetching real-time MTA data and detecting ghost buses.

2. **Start the backend server (in another terminal):**
   ```bash
   cd backend
   python app.py
   ```
   The server will run on `http://localhost:5000`

3. **Start the frontend:**
   ```bash
   cd frontend
   npm start
   ```
   The app will open in your browser at `http://localhost:3000`

## How It Works

1. **Data Ingestion**: The `ingestion.py` script continuously fetches vehicle positions and trip updates from MTA's GTFS-RT feeds.

2. **Anomaly Detection**: Buses are flagged as "ghost" if they don't have a corresponding trip update, indicating they might be erroneous reports.

3. **Data Storage**: Valid bus positions are stored in PostgreSQL with timestamps.

4. **Real-time Updates**: The Flask backend serves data via WebSocket connections, pushing updates every 5 seconds.

5. **Visualization**: The React frontend displays buses on a Leaflet map, with different markers for healthy and ghost buses.

## Project Structure

```
ghost-bus-detector/
├── backend/
│   ├── app.py              # Flask server with SocketIO
│   ├── ingestion.py        # MTA data ingestion script
│   ├── anomaly.py          # Ghost bus detection logic
│   ├── requirements.txt    # Python dependencies
│   └── ...                 # Other backend files
├── frontend/
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   ├── components/
│   │   │   └── MapComponent.jsx  # Map visualization
│   │   └── services/
│   │       └── ws.js       # WebSocket service
│   ├── package.json        # Node dependencies
│   └── ...                 # Other frontend files
└── README.md
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- MTA for providing real-time transit data
- Open source community for the amazing libraries used
- GTFS-RT specification for standardized transit data format
