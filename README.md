
# CodeCraftHub

A beginner-friendly REST API project built with Python and Flask that helps developers track courses they want to learn.

CodeCraftHub is designed for beginners who are learning:

- REST APIs
- Flask framework
- CRUD operations
- JSON file handling
- Backend development fundamentals

This project does NOT use a database. Instead, all course data is stored inside a simple JSON file (`courses.json`) to make learning easier.

---

# Project Features

✅ Create new courses  
✅ View all courses  
✅ View a single course by ID  
✅ Update existing courses  
✅ Delete courses  
✅ JSON file storage (No database required)  
✅ Auto-generated IDs  
✅ Input validation  
✅ Error handling  
✅ Beginner-friendly code structure  
✅ REST API architecture  

---

# Technologies Used

- Python 3
- Flask
- JSON File Storage

---

# Project Structure

```bash
CodeCraftHub/
│
├── app.py
├── courses.json
├── requirements.txt
└── README.md
```

---

# File Explanation

| File | Purpose |
|---|---|
| `app.py` | Main Flask REST API application |
| `courses.json` | Stores course data |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |

---

# Installation Guide

Follow these steps carefully.

---

# Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

Verify installation:

```bash
python --version
```

or

```bash
python3 --version
```

---

# Step 2: Create Project Folder

```bash
mkdir CodeCraftHub
cd CodeCraftHub
```

---

# Step 3: Create Virtual Environment (Recommended)

## Windows

```bash
python -m venv venv
venv\Scripts\activate
```

## Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# Step 4: Install Flask

Create a file called:

```bash
requirements.txt
```

Add this content:

```txt
Flask
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Step 5: Create app.py

Copy the Flask API code into:

```bash
app.py
```

---

# Step 6: Run the Application

```bash
python app.py
```

You should see:

```bash
* Running on http://127.0.0.1:5000
```

---

# Application URL

```bash
http://127.0.0.1:5000
```

---

# How JSON Storage Works

This project stores all data inside:

```bash
courses.json
```

Example:

```json
[
    {
        "id": 1,
        "name": "Python Flask Basics",
        "description": "Learn Flask fundamentals",
        "target_date": "2026-06-15",
        "status": "In Progress",
        "created_at": "2026-05-24T14:00:00"
    }
]
```

The file is automatically created if it does not exist.

---

# Course Data Structure

Each course contains:

| Field | Description |
|---|---|
| `id` | Auto-generated course ID |
| `name` | Course name |
| `description` | Course description |
| `target_date` | Completion target date |
| `status` | Learning status |
| `created_at` | Timestamp when course was created |

---

# Valid Status Values

Only these status values are allowed:

```txt
Not Started
In Progress
Completed
```

---

# REST API Endpoints

---

# 1. Create Course

## Endpoint

```http
POST /api/courses
```

## Example curl Command

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
-H "Content-Type: application/json" \
-d '{
    "name": "Python Flask Basics",
    "description": "Learn Flask framework",
    "target_date": "2026-06-15",
    "status": "Not Started"
}'
```

---

# 2. Get All Courses

## Endpoint

```http
GET /api/courses
```

## Example curl Command

```bash
curl http://127.0.0.1:5000/api/courses
```

---

# 3. Get Single Course

## Endpoint

```http
GET /api/courses/<id>
```

## Example

```bash
curl http://127.0.0.1:5000/api/courses/1
```

---

# 4. Update Course

## Endpoint

```http
PUT /api/courses/<id>
```

## Example curl Command

```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
-H "Content-Type: application/json" \
-d '{
    "name": "Advanced Flask",
    "description": "Learn advanced Flask APIs",
    "target_date": "2026-07-01",
    "status": "In Progress"
}'
```

---

# 5. Delete Course

## Endpoint

```http
DELETE /api/courses/<id>
```

## Example curl Command

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

---

# HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | Success |
| 201 | Created Successfully |
| 400 | Bad Request |
| 404 | Not Found |
| 500 | Server Error |

---

# Testing the API

You can test the API using:

- curl
- Postman
- Insomnia
- Thunder Client (VS Code Extension)

---

# Testing Flow for Beginners

Recommended order:

1. Create a course
2. Get all courses
3. Get a single course
4. Update the course
5. Delete the course

---

# Example Successful Response

```json
{
    "message": "Course created successfully",
    "course": {
        "id": 1,
        "name": "Python Flask Basics",
        "description": "Learn Flask framework",
        "target_date": "2026-06-15",
        "status": "Not Started",
        "created_at": "2026-05-24T14:00:00"
    }
}
```

---

# Error Handling Examples

---

# Missing Required Field

```json
{
    "error": "name is required"
}
```

---

# Invalid Status

```json
{
    "error": "Invalid status. Allowed values: ['Not Started', 'In Progress', 'Completed']"
}
```

---

# Invalid Date Format

```json
{
    "error": "target_date must be in YYYY-MM-DD format"
}
```

---

# Course Not Found

```json
{
    "error": "Course not found"
}
```

---

# Troubleshooting Guide

---

# Problem: Flask Not Installed

## Solution

Install Flask:

```bash
pip install Flask
```

---

# Problem: Port Already in Use

## Error

```bash
Address already in use
```

## Solution

Change Flask port:

```python
app.run(debug=True, port=5001)
```

---

# Problem: courses.json Not Created

## Solution

Make sure this function exists in `app.py`:

```python
initialize_json_file()
```

---

# Problem: JSON Decode Error

## Cause

Invalid JSON inside `courses.json`

## Solution

Delete the file and restart the application.

---

# Problem: Module Not Found

## Error

```bash
ModuleNotFoundError
```

## Solution

Activate virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

---

# Learning Goals

This project helps beginners understand:

- Flask basics
- REST APIs
- CRUD operations
- File handling
- JSON storage
- HTTP methods
- API testing
- Error handling
- Backend development

---

# Suggested Future Improvements

After learning the basics, you can upgrade the project with:

- SQLite or MongoDB
- User authentication
- JWT authentication
- React frontend
- Search and filtering
- Pagination
- Docker support
- Swagger/OpenAPI docs
- Deployment on Render or Railway

---

# Useful REST API Terms

| Term | Meaning |
|---|---|
| API | Application Programming Interface |
| REST | Standard way of building APIs |
| CRUD | Create, Read, Update, Delete |
| JSON | JavaScript Object Notation |
| Endpoint | API URL |
| HTTP | Communication protocol |
| Request | Data sent to server |
| Response | Data returned from server |

---

# Author

CodeCraftHub REST API Learning Project

Built for beginners learning Flask and REST APIs.

---
