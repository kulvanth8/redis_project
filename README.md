Redis Data Structure Implementation

Overview

This project demonstrates the implementation of CRUD (Create, Read, Update, and Delete) operations using Redis data structures in Python. It provides a simple menu-driven application to interact with Redis and perform operations on Strings, Hashes, Lists, and Sets.

Objective

The objective of this project is to understand and implement Redis data structures efficiently while demonstrating basic database operations using Python.

Technologies Used

- Python 3.x
- Redis
- redis-py (Python Redis Client)
- Visual Studio Code

Features

- Connects to a Redis server.
- Performs CRUD operations on Redis Strings.
- Performs CRUD operations on Redis Hashes.
- Performs CRUD operations on Redis Lists.
- Performs CRUD operations on Redis Sets.
- Interactive menu-driven interface.
- Displays assignment output in JSON format.

Project Structure

Redis_Data_Structure/
│
├── redis_crud.py
├── requirements.txt
└── README.md

Installation

1. Ensure Redis Server is installed and running.
2. Install the required Python package:

pip install -r requirements.txt

3. Run the application:

python redis_crud.py

Sample Output

{
    "string_status": "set",
    "hash_fields": 5,
    "list_length": 10
}

Learning Outcomes

- Understanding Redis data structures.
- Implementing CRUD operations using Python.
- Managing data efficiently with Redis.
- Building a simple command-line application.

Author

Malla Kulvanth Bhavani Sankar