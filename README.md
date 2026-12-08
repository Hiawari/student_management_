# Student Management REST API

A beginner-friendly REST API built with Python and Flask. It supports GET, POST, PUT and DELETE operations with JSON input and output.

## Requirements
- Python 3.9 or newer
- pip

## Run locally
1. Download or clone this repository.
2. Open a terminal in this folder.
3. (Optional) Create a virtual environment:
   - Windows: `python -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start the server: `python app.py`
6. Open `http://127.0.0.1:5000`. Keep the terminal running while testing.

## API routes

| Method | URL | Purpose | Success status |
|---|---|---|---|
| GET | `/students` | List all students | 200 |
| GET | `/students/1` | Get one student | 200 |
| POST | `/students` | Create a student | 201 |
| PUT | `/students/1` | Update a student | 200 |
| DELETE | `/students/1` | Delete a student | 200 |

GET, PUT and DELETE return `404 Not Found` when the student ID does not exist. Invalid JSON or missing required fields return `400 Bad Request`.

## Test with Postman

Base URL: `http://127.0.0.1:5000`

**GET all:** `GET /students`

**POST:** `POST /students`, choose Body → raw → JSON:
```json
{"name":"Divya","course":"Computer Science"}
```

**PUT:** `PUT /students/1`, Body → raw → JSON:
```json
{"name":"Divya Lakshmi","course":"Computer Science"}
```

**DELETE:** `DELETE /students/1`

**Missing record:** `GET /students/999` should return status `404`.

## Test with curl

```bash
curl http://127.0.0.1:5000/students

curl -X POST http://127.0.0.1:5000/students -H "Content-Type: application/json" -d '{"name":"Divya","course":"Computer Science"}'

curl -X PUT http://127.0.0.1:5000/students/1 -H "Content-Type: application/json" -d '{"name":"Divya Lakshmi","course":"Computer Science"}'

curl -X DELETE http://127.0.0.1:5000/students/1

curl -i http://127.0.0.1:5000/students/999
```

## Project structure
```text
student_management_api/
├── app.py
├── requirements.txt
└── README.md
```

## Design notes
- Data is stored in memory, so it resets when the server restarts.
- IDs are assigned automatically.
- This is a small learning project and does not use a database.
