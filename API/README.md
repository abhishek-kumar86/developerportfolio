
# API Interaction Using Python

## Project Information

- Student Name: Abhishek Kumar
- Roll Number: 2601060086
- Section: C
- Course: CS Fundamentals and Career Pathways
- Project: Beginner Developer Ecosystem Portfolio

## Objective

The objective of this practical is to understand API interaction using Python, retrieve data from an online API, and save the received data in JSON format.

## API Used

JSONPlaceholder

API Endpoint:
https://jsonplaceholder.typicode.com/posts

## Files Included

### 1. api_request.py

A Python script that:
- Connects to the JSONPlaceholder API.
- Sends an HTTP GET request.
- Checks the response status code.
- Converts the response into JSON data.
- Saves the received data in api_response.json.

### 2. api_response.json

Contains 100 posts received from the JSONPlaceholder API.

### 3. README.md

Contains project details, execution instructions, and results.

## Tools and Technologies

- Python 3
- Requests Library
- JSON
- Ubuntu Linux
- WSL 2
- GitHub

## Installation

Install the Requests library:

    sudo apt install python3-requests -y

## Execution

Run the Python script:

    python3 api_request.py

## Execution Result

- API Connection: Successful
- HTTP Status Code: 200
- Total Posts Received: 100
- JSON File: Successfully Created

## Conclusion

I successfully connected to a public API using Python and retrieved 100 posts. The received data was saved in JSON format. This practical helped me understand API requests, HTTP status codes, and JSON data handling.
