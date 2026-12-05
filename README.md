# User Profile Card Generator

A Flask and SQLite web application that accepts user details
through an HTML form and displays a formatted profile card.

## Technologies
- Python
- Flask
- SQLite
- HTML
- CSS

## Features
- Create a profile using name, bio and image URL.
- Process form data using an HTTP POST request.
- Store profiles in SQLite.
- Display all previously created profiles.
- Validate submitted information.

## Installation

1. Install Python 3.
2. Create and activate a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Run:

   python app.py

5. Open http://127.0.0.1:5000

## Database
SQLite database is automatically created at database/profiles.db.

## Main POST endpoint
POST /create

Form fields:
- name
- bio
- image_url
