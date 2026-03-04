🔗 FastAPI URL Shortening Service

A URL shortening API service built with Python and FastAPI. This project is a solution to the [roadmap.sh URL Shortening Device](https://roadmap.sh/projects/url-shortening-service).

🚀 Features

Shorten URLs: Generate unique, short aliases for long URLs using hashids.

Fast Redirection: Instantly redirect users to the original URL using 307 Temporary Redirect.

Asynchronous Tracking: Silently track click statistics (IP address, User-Agent, timestamp, and click count) using FastAPI BackgroundTasks without slowing down the redirection process.

Detailed Analytics: Retrieve nested JSON statistics for any short URL using SQLModel relationships.

🛠️ Tech Stack

Framework: FastAPI

Database: SQLite

ORM: SQLModel

ID Encoding: Hashids

⚙️ Getting Started

Prerequisites

Make sure you have Python 3.9+ installed on your machine.

Installation

Clone the repository:

git clone [https://github.com/dablank192/url-shortening-device.git]


Create a virtual environment and activate it:

python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate


Install the dependencies:

pip install -r requirements.txt


Run the application:

uvicorn main:app --reload


The API will be available at http://127.0.0.1:8000. You can explore the interactive API documentation at http://127.0.0.1:8000/docs (Swagger UI).

📡 API Endpoints

Method

Endpoint

Description

POST

/url

Create a new short URL.

GET

/{short_code}

Redirect to the original URL & track stats in the background.

GET

/url/stats/{short_code}

Get details and click statistics for a specific short URL.

Example Request (Create Short URL)

curl -X 'POST' \
  '[http://127.0.0.1:8000/url](http://127.0.0.1:8000/url)' \
  -H 'Content-Type: application/json' \
  -d '{
  "url": "[https://roadmap.sh/projects/url-shortening-service](https://roadmap.sh/projects/url-shortening-service)"
}'


🧠 Architecture Highlights

Clean Architecture: Separation of concerns using Repositories and Endpoints.

Defensive Programming: Implemented Null checks and robust error handling (404 Not Found) for database queries.

Lazy Loading: Optimized database queries utilizing SQLModel relationships to prevent the N+1 query problem and Cartesian Products.
