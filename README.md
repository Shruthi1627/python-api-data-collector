.# Python API Data Collector

## Project Description
A Python project that collects data from a REST API and stores the required information in a JSON file.

This project uses the JSONPlaceholder API to retrieve post data and save selected fields into `posts.json`.

## Technologies Used
- Python
- Requests Library
- REST API
- JSON

## Project Structure

```text
python-api-data-collector/
│
├── main.py
├── posts.json
├── requirements.txt
└── README.md
```

## Features
- Fetches data from a REST API.
- Extracts selected fields such as ID, user ID, and title.
- Stores collected data in a JSON file.
- Handles HTTP errors and request timeouts.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Shruthi1627/python-api-data-collector.git
```

2. Navigate to the project folder:

```bash
cd python-api-data-collector
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Execute the following command:

```bash
python main.py
```

## Output

The collected API data is saved in `posts.json`.

## Learning Outcomes
- Python API integration
- HTTP requests and response handling
- JSON data processing
- Exception handling
- Working with Python libraries
