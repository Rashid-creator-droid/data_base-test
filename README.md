# Data Base Testing

## Description

### This project is designed for automated testing of a database. It covers:

- Adding a new entry
- Processing test data

## Installation
Before running the tests, you need to initialize a MySQL database and import the database dump from:
https://github.com/tquality-education/db_task_dump.git

### Clone the repository:

```bash
    git clone https://github.com/tquality-education/r.ayupov.git
``` 

### Go to the project folder:

```bash
    cd r.ayupov
``` 

### Deploy a virtual environment:

```bash
    python -m venv venv
``` 

### Enable a virtual environment:

<details>
  <summary>Windows</summary>

```bash
    venv\Scripts\activate.bat
``` 

</details>
<details>
  <summary>Linux & MacOS</summary>

```bash
    source venv/bin/activate
``` 

</details>

### Install the dependencies:

```bash
    pip install -r requirements.txt
``` 

## Running the Tests

### Basic Run

```bash
    pytest
```

## Database Configuration and Author Data
You need to add your database credentials and test author information
to the database configuration file, following the example below:
```json
{
    "user": "db_user",
    "password": "db_password",
    "host": "localhost",
    "port": "3306",
    "db": "union_reporting",
    "tests_folder": [
        "userinyerface"
    ],
    "build_number": 0,
    "author": {
        "name": "user_example",
        "email": "example@example.example",
        "login": "example"
    }
}