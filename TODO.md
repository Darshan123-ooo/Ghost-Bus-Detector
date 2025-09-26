# TODO: Fix Buses Not Showing on Web Map

## Steps to Complete
- [x] Fix backend_main.py: Remove incorrect local detect_ghost_bus definition to use the imported one from anomaly.py
- [x] Add uvicorn run code to backend_main.py to start the FastAPI server on port 8000
- [x] Run the backend server to ensure WebSocket is active
- [x] Update frontend App.js to include dashboard with connection status, bus counts
- [x] Update App.css for attractive styling with dashboard on left, map on right
- [x] Update MapComponent.jsx to accept buses as prop from App
- [x] Test the frontend to verify the new interface is displaying correctly

## Information Gathered
- Frontend MapComponent.jsx subscribes to WebSocket at ws://localhost:8000/ws and expects bus data with keys: bus_id, latitude, longitude, timestamp, is_ghost
- Backend backend_main.py has the correct FastAPI WebSocket endpoint that fetches live MTA bus data and sends it in the expected format
- Issue: Local detect_ghost_bus function in backend_main.py has wrong signature, overriding the imported correct one, causing runtime errors
- Backend needs to run on port 8000 to match frontend WebSocket URL

## Plan
1. Edit backend_main.py to remove the faulty detect_ghost_bus redefinition
2. Add server startup code to run on port 8000
3. Execute the backend server
4. Verify buses appear on the map

## Dependent Files
- backend/backend_main.py (primary fix)
- frontend/src/services/ws.js (already correct, no changes needed)
- frontend/src/components/MapComponent.jsx (already correct, no changes needed)

## Followup Steps
- After fixes, run backend and frontend
- Check browser console for WebSocket connection status
- If no buses, check backend logs for data fetching errors

# TODO: Run Backend and Frontend

- [ ] Install backend dependencies: pip install -r backend/requirements.txt
- [ ] Run backend server: python backend/app.py
- [ ] Install frontend dependencies: cd frontend && npm install
- [ ] Run frontend dev server: cd frontend && npm start
