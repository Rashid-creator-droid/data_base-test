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
to the database configuration file .env, following the example below:
```ENV
DB_USER=USER
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=union_reporting
