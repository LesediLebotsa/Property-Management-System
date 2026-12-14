# RentLedger

A Property Management System built with Python and FastAPI for managing residential rental properties, tenants and monthly rental payments.

## About the Project

This is a personal software development project aimed at simplifying the management of residential rental properties.


The system is being developed to manage a property consisting of 17 rental units, where each unit has its own rental amount and tenant.

The main goal is to make it easier to keep track of tenants, record rental payments, monitor outstanding balances and generate monthly financial reports.

The application will also include WhatsApp integration to automate rental reminders and payment notifications.

## Features

The system is planned to include the following features:

* Tenant Management: Store and manage tenant information, contact details and rental agreements.
* Unit Management: Keep track of rental units, occupancy and monthly rental amounts.
* Payment Management: Record EFT and cash payments, including partial payments.
* Outstanding Balances: Automatically calculate how much each tenant still owes.
* Dashboard: Display an overview of rental income, payments received and outstanding amounts.
* Reports: Generate monthly and yearly rental income reports.
* WhatsApp Notifications: Send automated payment reminders and payment confirmations.

## Technology Stack

* Technology	Purpose
* Python	Backend programming language
* FastAPI	REST API development
* PostgreSQL	Relational database
* SQLAlchemy	Database ORM
* Alembic	Database migrations
* Pydantic	Data validation
* Pytest	Automated testing

## Database Design

System uses PostgreSQL as its relational database.

The database is designed around the main components of the application, including properties, rental units, tenants, leases and payment records.

The Entity Relationship Diagram (ERD) below illustrates the database structure and the relationships between the different entities.

### Entity Relationship Diagram
The database currently consists of the following entities:

![ERD](arch_diagrams/ERD.png)

Getting Started

Requirements

* Python 3.12 or newer
* PostgreSQL
* Git

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd rentledger

2. Create a virtual environment

python -m venv .venv

Activate it:

Windows:

.venv\Scripts\activate

macOS/Linux:

source .venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Configure environment variables

Create a .env file in the project root using .env.example as a reference.

Update the database connection details and other configuration values.

5. Run the application

uvicorn main:app --reload

The API will be available at:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

Payment Handling

The system will support both EFT and cash payments.

Tenants are expected to pay their rent by the 1st of each month.

Partial payments will also be supported, allowing multiple transactions to be recorded against the same monthly rental amount.

Outstanding balances will be calculated automatically based on the amount due and payments received.

# Project Status

Currently in development.

Initial work is focused on setting up the FastAPI backend, database connection and project structure.

Future Plans

* Complete tenant and unit management.
* Implement rental agreement management.
* Develop payment recording and allocation.
* Add monthly rental charge generation.
* Implement financial reporting.
* Integrate WhatsApp Business Cloud API.
* Add authentication and access control.
* Deploy the application.