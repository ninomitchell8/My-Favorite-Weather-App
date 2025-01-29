# My Favorite Weather APP
#### Video Demo:  https://youtu.be/RvNgiykhv9Q

#### Description :

The Weather Tracker application is a Flask-based web application designed to provide users with weather updates for their favorite cities. Users can register, log in, and save their favorite cities to receive real-time weather information. The app leverages the OpenWeather API to fetch data and displays the temperature, weather description, and the temperature difference between two selected cities.

This project was developed as part of a course project to demonstrate proficiency in web development, database management, and API integration.

#### Key Features

User Authentication: Secure user registration and login functionality.

Passwords are hashed using werkzeug.security for security.

User sessions are managed with Flask-Session.

#### City Weather Tracking:

Users can save two cities (Favorite City and Second Favorite City).

Real-time weather data is fetched for the saved cities, including temperature and a brief weather description.

The temperature difference between the two cities is calculated and displayed.

#### Error Handling:

Provides meaningful error messages when invalid inputs are submitted (e.g., invalid city names).

Ensures users cannot register with duplicate usernames or the same favorite and second favorite cities.

Dynamic Updates:

Users can update their favorite and second favorite cities from the app interface.

#### File Structure

#### app.py

This is the main application file and contains all the route definitions and core logic. Key routes include:

/index: This is the home page file. It renders the weather of both cities and the temperature delta between them.

/register: its a file where the user registers him or herself. The user must enter: username, password, select a favorite city and a second favorite city. This get posted to the project database if all conditions are met.

/login: Registered user has to enter a valid password and username. If conditions are met user will be directed to the homepage displaying selected cities and conditions.

/logout: Logs the user out and clears the session.

/favorite: Enables users to update their Favorite City.

/second_favorite: Enables users to update their Second Favorite City.

####  helpers.py

Contains helper functions, including:

apology(): Renders error messages in a user-friendly format.

login_required(): A decorator to restrict access to certain routes unless the user is logged in.

get_weather(): Fetches weather data from the OpenWeather API and returns it in a structured format.

#### templates/

This directory contains the HTML templates for the application, rendered dynamically using Jinja2. HTML files are called from this directory.

index.html: Displays the weather data for the two cities.

layouts.html: This is the templating file which will consist of all the links, script, style and footer. All HTML files in this will use this file, so that each page use the same fonts, styles etc.

register.html: User registration form. User must enter: username, password, select a favorite city and a second favorite city. This get posted to the project database if all conditions are met.

login.html: User login form.

favorite.html: Form to update the Favorite City.

second_favorite.html: Form to update the Second Favorite City.

apology.html: Displays error messages.

#### styles/

All the css files and image files are located in this directory.


#### weather.db

An SQLite3 database that stores user information, including usernames, hashed passwords, and saved city preferences.

Design Decisions

Database Design

The users table in the weather.db database was structured to include:

id: A unique identifier for each user.

username: The username for login.

hash: The hashed password.

city1: The Favorite City.

city2: The Second Favorite City.

The users table schema:

CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL, username TEXT NOT NULL, hash TEXT NOT NULL, city1 TEXT NOT NULL, city2 TEXT NOT NULL)

#### API Integration

The OpenWeather API was selected for its reliability and comprehensive weather data. To ensure efficient API usage, the app validates city names before storing them in the database.

#### Error Handling

Special attention was given to error handling to enhance user experience. Examples include:

Preventing duplicate usernames during registration.

Validating city names and handling API errors gracefully.

Ensuring Favorite City and Second Favorite City are distinct.

#### Security

User passwords are securely hashed before storage.

User sessions are managed to ensure session persistence and security.

#### Challenges and Solutions

Handling Invalid City Names:

Initially, invalid city names caused application crashes. This was resolved by adding error checks in the get_weather() function and displaying appropriate error messages to users.

Managing API Rate Limits:

To prevent exceeding the OpenWeather API rate limit, the app minimizes API calls by validating city names only when necessary.

#### User Experience

The initial design lacked intuitive error messages. This was improved by using the apology() function to provide detailed feedback.

#### User Interface

"My favorite Weather App" are dark themed with Neon text and buttons. This theme are normally used by Software Developers, its symbolic to the fact that I am ready to transition into becoming a Software Developer.

#### Future Enhancements

Mobile Responsiveness: Update templates to be fully responsive on mobile devices.

Additional Features:

Support for saving more than two cities.

Display more weather details, such as humidity and wind speed.

Enhanced Security:

Implement two-factor authentication.

Encrypt user data in the database.

Caching: Reduce API calls by caching weather data for a short period.

This project represents a culmination of key web development concepts, integrating user authentication, database management, and third-party API usage to deliver a functional and user-friendly application.



