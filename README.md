NexRoute AI

Real-Time Logistics \& Supply Chain Control Tower



NexRoute AI is a logistics monitoring application designed to demonstrate vehicle GPS tracking, location history, and real-time fleet monitoring through a web dashboard.



Features



\- Fleet monitoring dashboard

\- Vehicle GPS location history

\- Interactive vehicle map using Leaflet and OpenStreetMap

\- REST APIs built with Django REST Framework

\- Real-time updates using WebSockets and Django Channels

\- Redis-backed message delivery

\- Token-based API authentication



Technology Stack



\- Frontend:React.js, Vite, CSS

\- Backend: Python, Django, Django REST Framework

\- Real-time communication: Django Channels, WebSockets

\- Message layer: Redis

\- Database: PostgreSQL / PostGIS (as configured)

\- Maps: Leaflet, OpenStreetMap



&#x20;Project Structure



\- `frontend/` — React dashboard

\- `backend/` — Django API and real-time tracking services



Running Locally

Backend



1\. Open a terminal in the `backend` directory.

2\. Activate the Python virtual environment.

3\. Install dependencies from the project's requirements file.

4\. Configure the database, environment variables, and Redis.

5\. Run database migrations.

6\. Start the Django ASGI server.



Frontend



1\. Open a terminal in the `frontend` directory.

2\. Install dependencies using `npm install`.

3\. Start the development server using `npm run dev`.



Refer to the project configuration and environment setup for the exact commands.



GPS Data



The application can display recorded GPS locations and receive real-time location events. Simulated tracking data is used for development and testing; a physical GPS device or external tracking feed must be integrated for live vehicle telemetry.



Security



Keep Django secret keys, database passwords, and authentication tokens out of source control. Configure credentials using environment variables.

Project Status



Developed as a real-time logistics software project demonstrating REST API integration, geospatial visualization, authentication, and WebSocket communication.

