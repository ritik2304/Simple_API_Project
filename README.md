# Simple Flask API

A beginner-friendly REST API project built using Flask.

## Author

Ritik Ranjan Sahoo

## Features

- Create API endpoints
- Return JSON data
- Product list API
- Simple backend project

## Technologies Used

- Python
- Flask

## Installation

Install Flask:

pip install flask

## Folder Structure

simple-api/
│── app.py
│── requirements.txt
│── README.md

## How to Run

Run the server:

python app.py

Open in browser:

http://127.0.0.1:5000/products

## API Endpoints

### Home Route

GET /

Returns welcome message.

### Products Route

GET /products

Returns list of products in JSON format.

## Example Response

[
  {
    "id": 1,
    "name": "Laptop",
    "price": 50000
  }
]

## Learning Outcomes

- REST APIs
- JSON responses
- Backend development basics

