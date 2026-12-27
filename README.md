# Flask Project – Version 1

## Overview

This is my first experimental web application built using Flask, a Python web framework.

The purpose of this project is to understand how HTML forms communicate with a Python backend through Flask routes and HTTP requests.

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- PyCharm

## Version 1 – Implemented Features

- Flask application initialization.
- Homepage routing using `@app.route('/')`.
- HTML template rendering using `render_template()`.
- Login and feedback form interface.
- Form submission using the HTTP POST method.
- Receiving submitted form data using `request.form`.
- Retrieving username, email and feedback in Python.
- Displaying submitted form details in the PyCharm terminal.
- CSS styling and semantic HTML5 elements.

## Project Structure

```text
Flask-Project/
├── app.py
├── templates/
│   └── index.html
└── static/
```

## What I Learned

- Creating and running a Flask application.
- Understanding Flask routes and Python functions.
- Connecting HTML templates with Flask.
- Understanding GET and POST requests.
- Receiving HTML form data using Flask's `request` object.
- Understanding how browser form submissions reach the Python backend.
- Using Python to process submitted information.

## Current Status

**Version 1 – Basic Flask Backend and HTML Form Integration**

The application can receive submitted username, email and feedback information and display it in the PyCharm terminal.

The application does not yet include MySQL integration, persistent data storage, user authentication or password hashing.

## Future Improvements

- Connect Flask with MySQL.
- Store user registration details.
- Implement secure password hashing and authentication.
- Store and retrieve feedback.
- Implement CRUD operations.
- Improve validation and application security.

## Learning Journey

This project is part of my independent journey into Python backend development. I started with HTML and CSS fundamentals and gradually explored how Flask connects frontend forms with Python application logic.

**Author:** Hari
