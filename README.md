# School Bus Tracking and Transport Management System

A Django-based web application for managing school transport operations and monitoring school buses using GPS coordinates sent from the **Traccar Client** mobile application.

The system brings transport administration and bus-location monitoring into one platform. Administrators and school management can manage transport records, while parents can view relevant bus-location information for their learners.

## Key Features

### User and account management
- Role-based access for administrators, school management, drivers and parents.
- Parent and learner record management.
- Separate dashboards and views for different user roles.

### Transport management
- Register and manage buses and drivers.
- Create and manage transport routes and pickup points.
- Assign learners to buses and transport arrangements.
- Schedule trips and manage trip start and completion.

### GPS bus tracking
- Receive GPS coordinates sent by a phone running Traccar Client.
- Associate incoming coordinates with a bus using its registered tracking device ID.
- Store bus location history, including coordinates and available timestamp, speed and accuracy information.
- Display live bus-location information in the web application.
- Provide parent-facing access to relevant bus-location information.

### Notifications and reports
- In-app notifications and email notifications.
- Transport dashboards and summary statistics.
- Transport reports to support monitoring and administration.

## Application Screenshots

The screenshots below show the main user interfaces and workflows available in the application.

### Output Forms

The application provides role-specific dashboards for administrators, parents and drivers.
The parent-facing bus location page displays the learner's assigned bus and its latest reported location on the map.
The transport reports page presents trip records, trip status distribution and trip activity trends to support transport monitoring.

![Administrator, parent and driver dashboards](docs/screenshots/output-forms.png)


### Input Forms

The system includes forms for signing in and managing users, parents, learners, drivers, buses, routes, transport assignments and trip status.

![Login, user, parent, learner, driver, bus, route, assignment and trip forms](docs/screenshots/input-forms.png)

## How Traccar Client Connects to the Application

The mobile **Traccar Client** app is used as the GPS source. When installed on a phone carried in the bus, it can send the phone's location to the Django application's GPS receiving endpoint.

The application receives the submitted device identifier and coordinates, identifies the matching bus, and saves the location in the database. The web application can then use the stored location for its tracking views.

### GPS receiving endpoint

```text
https://YOUR-DOMAIN/api/tracking/gps/
```

For local development:

```text
http://127.0.0.1:8000/api/tracking/gps/
```

The current Django endpoint accepts **GET and POST** requests and reads these fields:

| Field | Required | Description |
|---|---:|---|
| `deviceid` | Yes | Device identifier registered against the bus |
| `lat` | Yes | Latitude |
| `lon` | Yes | Longitude |
| `timestamp` | No | Unix timestamp in seconds |
| `speed` | No | Device-reported speed |
| `accuracy` | No | GPS accuracy value |

The endpoint also recognises `device_id` or `id` as alternative names for the device identifier.

### Connecting a phone

1. Install **Traccar Client** on the phone that will travel with the bus.
2. Configure the client to send location updates to the application's GPS receiving endpoint, using a request format that submits the fields listed above.
3. In the Django application, register the same device identifier in the bus record's tracking device ID field.
4. Allow the phone to access location services and background location permissions as required by the phone's operating system.
5. Start sending location updates and check the application's tracking page to confirm that the bus location is being received.

**Important:** This project implements its own Django GPS receiving endpoint. It does not, by itself, establish a connection to a separate Traccar Server or use the Traccar Server API. Configure Traccar Client to send the expected fields to this application's endpoint. Traccar Client settings and available request options can vary by app version, so verify the configured request format against the fields above.

## Technology Stack

- **Backend:** Python, Django 5.2
- **Frontend:** Django Templates, HTML, CSS and JavaScript
- **Database:** SQLite for local development
- **GPS source:** Traccar Client on a GPS-enabled mobile phone
- **Notifications:** Django email integration and in-app notifications

## Project Structure

```text
Bus_Tracking_System/
├── accounts/        # User, parent and learner accounts
├── config/          # Django project settings and root URLs
├── notifications/   # In-app and email notifications
├── reports/         # Dashboard and transport reports
├── tracking/        # GPS receiving and bus tracking
├── transport/       # Buses, drivers, routes, assignments and trips
├── static/          # CSS and JavaScript assets
├── templates/       # HTML templates
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation and Local Setup

### Requirements

- Python 3.10 or newer
- pip
- Git (if cloning the repository)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example environment file:

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

Generate a new Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Add the generated value to `.env` as `DJANGO_SECRET_KEY`. Review the other variables in `.env.example` and configure email settings if email notifications are required.

Never commit `.env` or publish secret keys, email passwords, or other credentials.

### 5. Create the database

```bash
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open the application at:

```text
http://127.0.0.1:8000/
```

## Important Configuration Notes

- The repository does not include the local SQLite database. Running migrations creates a fresh database.
- Register buses and their tracking device IDs in the application before sending GPS updates.
- Configure the Traccar Client phone to send updates to the deployed application's reachable HTTPS endpoint when testing outside the local network.
- Configure `DJANGO_DEBUG`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, email settings and HTTPS appropriately for the deployment environment.

## Security Considerations

This repository is a development and portfolio project. Review and strengthen security before using it for real school transport operations or exposing it to the public internet.

In particular:

- The current GPS receiving endpoint is CSRF-exempt and accepts unauthenticated GET and POST requests. Add device authentication (preferably a unique credential for each tracker), restrict it to POST, validate incoming data and apply rate limiting before public deployment.
- Restrict trip start and completion actions to the appropriate authorised roles or assigned drivers.
- Use HTTPS for GPS submissions and the web application.
- Keep credentials and environment files out of version control.
- Protect learner, parent, staff and location data. Use appropriate access controls, retention rules and database backups.
- Use a production-ready database and deployment configuration for live operations.

## Testing

Run Django's system checks with:

```bash
python manage.py check
```

Run the project's tests with:

```bash
python manage.py test
```

Add and maintain tests for account permissions, transport workflows, GPS data validation and parent access as the application develops.

## Future Improvements

Potential areas for further development include authenticated GPS-device submissions, automated tracking alerts, geofencing, route deviation detection, improved trip notifications and expanded transport analytics.

## License

All rights reserved. See the repository license and usage terms.
