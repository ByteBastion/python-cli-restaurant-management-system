# Restaurant Management System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Database-SQLite-lightgrey?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Interface-CLI-orange?style=for-the-badge" alt="CLI"/>
  <img src="https://img.shields.io/badge/Library-Rich-purple?style=for-the-badge" alt="Rich"/>
</p>

## Overview

The **Restaurant Management System** is a Python-based command-line application designed to simulate basic restaurant operations, including customer authentication, food ordering, cart management and bill generation.

The application uses Object-Oriented Programming (OOP) to organize its functionality and SQLite to store customer information persistently.

The terminal interface is enhanced using the Rich library to provide structured tables and a more readable user experience.

## Features

### Customer Management
- Customer registration and login.
- Phone number and email validation.
- Duplicate customer detail checking.
- OTP-based verification demonstration.

### Restaurant Ordering
- Browse food categories and menu items.
- Select food items and quantities.
- Add items to the cart.
- Modify cart quantities.

### Billing and Payment
- Generate an itemized bill.
- Calculate order totals.
- Simulate the payment process.
- Display an order completion message.

### Database Management
- SQLite database integration.
- Store customer registration details.
- Retrieve customer records.
- View customer database records through the application.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite3 | Customer data storage |
| Rich | Enhanced terminal interface |
| Regular Expressions | Input validation |
| Random | OTP generation demonstration |

## Project Structure

```text
restaurant-management-system/
│
├── main.py
├── README.md
└── new_data.db    # Generated locally when the application runs
```

The SQLite database is generated locally by the application if it does not already exist.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/python-project-lab.git
```

### 2. Navigate to the project directory

```bash
cd python-project-lab/restaurant-management-system
```

### 3. Install dependencies

```bash
pip install rich
```

SQLite3 and the other modules used from Python's standard library do not require separate installation.

### 4. Run the application

```bash
python main.py
```

## Application Workflow

1. Launch the application.
2. Choose Login or Sign Up.
3. Complete the customer verification process.
4. Browse the restaurant menu.
5. Select food items and quantities.
6. Review and modify the shopping cart.
7. Generate the bill.
8. Complete the simulated payment process.

## Database

This project uses SQLite for persistent customer data storage.

The `user` table stores customer information such as:

- Customer name
- Phone number
- Email address

The database is created automatically when the application initializes its database connection and table setup.

**Note:** OTP verification is currently a demonstration in the terminal. It does not send an actual SMS or email. Payment is also simulated and does not process real transactions.

## Learning Outcomes

Building this project helped explore:

- Object-Oriented Programming in Python.
- SQLite database connectivity.
- SQL queries and CRUD operations.
- Input validation using regular expressions.
- User authentication workflows.
- Shopping cart and billing logic.
- Python libraries and terminal interface enhancement.
- Application debugging and error handling.

## Future Improvements

- Integrate real SMS or email OTP delivery.
- Add order history and order tracking.
- Introduce separate administrator and customer roles.
- Add menu management functionality.
- Generate downloadable invoices.
- Implement secure password hashing.
- Integrate a real payment gateway.

## Author

**Vinayak Sharma**

Python Developer

---

<p align="center">
  <b>Built with Python. Designed to solve practical problems.</b>
</p>