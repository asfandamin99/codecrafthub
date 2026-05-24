
from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

# Create Flask application
app = Flask(__name__)

# JSON file name where courses will be stored
COURSES_FILE = "courses.json"

# Valid status options
VALID_STATUSES = ["Not Started", "In Progress", "Completed"]


# ---------------------------------------------------
# Helper Function: Create JSON file if it doesn't exist
# ---------------------------------------------------
def initialize_json_file():
    """
    Creates the courses.json file automatically
    if it does not already exist.
    """

    if not os.path.exists(COURSES_FILE):
        with open(COURSES_FILE, "w") as file:
            json.dump([], file, indent=4)


# ---------------------------------------------------
# Helper Function: Read courses from JSON file
# ---------------------------------------------------
def read_courses():
    """
    Reads all courses from the JSON file.
    Returns a list of courses.
    """

    try:
        with open(COURSES_FILE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        # Handle invalid JSON format
        return []

    except Exception as e:
        print(f"Error reading file: {e}")
        return []


# ---------------------------------------------------
# Helper Function: Write courses to JSON file
# ---------------------------------------------------
def write_courses(courses):
    """
    Writes course data into the JSON file.
    """

    try:
        with open(COURSES_FILE, "w") as file:
            json.dump(courses, file, indent=4)

        return True

    except Exception as e:
        print(f"Error writing file: {e}")
        return False


# ---------------------------------------------------
# Helper Function: Generate next course ID
# ---------------------------------------------------
def generate_course_id(courses):
    """
    Generates the next course ID automatically.
    """

    if not courses:
        return 1

    # Find highest existing ID
    highest_id = max(course["id"] for course in courses)

    return highest_id + 1


# ---------------------------------------------------
# Helper Function: Validate Course Data
# ---------------------------------------------------
def validate_course_data(data):
    """
    Validates incoming course data.
    Returns error message if invalid.
    """

    required_fields = [
        "name",
        "description",
        "target_date",
        "status"
    ]

    # Check missing fields
    for field in required_fields:
        if field not in data or not str(data[field]).strip():
            return f"{field} is required"

    # Validate status
    if data["status"] not in VALID_STATUSES:
        return (
            f"Invalid status. "
            f"Allowed values: {VALID_STATUSES}"
        )

    # Validate date format
    try:
        datetime.strptime(data["target_date"], "%Y-%m-%d")
    except ValueError:
        return "target_date must be in YYYY-MM-DD format"

    return None


# ---------------------------------------------------
# API Endpoint: GET all courses
# ---------------------------------------------------
@app.route("/api/courses", methods=["GET"])
def get_all_courses():
    """
    Returns all courses.
    """

    courses = read_courses()

    return jsonify(courses), 200


# ---------------------------------------------------
# API Endpoint: GET single course by ID
# ---------------------------------------------------
@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """
    Returns a single course by ID.
    """

    courses = read_courses()

    # Find course
    course = next(
        (course for course in courses if course["id"] == course_id),
        None
    )

    if not course:
        return jsonify({
            "error": "Course not found"
        }), 404

    return jsonify(course), 200


# ---------------------------------------------------
# API Endpoint: CREATE new course
# ---------------------------------------------------
@app.route("/api/courses", methods=["POST"])
def create_course():
    """
    Creates a new course.
    """

    try:
        data = request.get_json()

        # Check if JSON body exists
        if not data:
            return jsonify({
                "error": "Request body must be JSON"
            }), 400

        # Validate data
        validation_error = validate_course_data(data)

        if validation_error:
            return jsonify({
                "error": validation_error
            }), 400

        courses = read_courses()

        # Create new course object
        new_course = {
            "id": generate_course_id(courses),
            "name": data["name"],
            "description": data["description"],
            "target_date": data["target_date"],
            "status": data["status"],
            "created_at": datetime.now().isoformat()
        }

        # Add course to list
        courses.append(new_course)

        # Save to JSON file
        success = write_courses(courses)

        if not success:
            return jsonify({
                "error": "Failed to save course"
            }), 500

        return jsonify({
            "message": "Course created successfully",
            "course": new_course
        }), 201

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------------------------------------------
# API Endpoint: UPDATE course
# ---------------------------------------------------
@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """
    Updates an existing course.
    """

    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Request body must be JSON"
            }), 400

        # Validate input data
        validation_error = validate_course_data(data)

        if validation_error:
            return jsonify({
                "error": validation_error
            }), 400

        courses = read_courses()

        # Find course index
        course_index = next(
            (
                index
                for index, course in enumerate(courses)
                if course["id"] == course_id
            ),
            None
        )

        # Course not found
        if course_index is None:
            return jsonify({
                "error": "Course not found"
            }), 404

        # Keep existing created_at timestamp
        existing_created_at = courses[course_index]["created_at"]

        # Update course data
        updated_course = {
            "id": course_id,
            "name": data["name"],
            "description": data["description"],
            "target_date": data["target_date"],
            "status": data["status"],
            "created_at": existing_created_at
        }

        # Replace old course
        courses[course_index] = updated_course

        # Save updates
        success = write_courses(courses)

        if not success:
            return jsonify({
                "error": "Failed to update course"
            }), 500

        return jsonify({
            "message": "Course updated successfully",
            "course": updated_course
        }), 200

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------------------------------------------
# API Endpoint: DELETE course
# ---------------------------------------------------
@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """
    Deletes a course by ID.
    """

    try:
        courses = read_courses()

        # Find course
        course = next(
            (course for course in courses if course["id"] == course_id),
            None
        )

        # Check if course exists
        if not course:
            return jsonify({
                "error": "Course not found"
            }), 404

        # Remove course
        courses = [
            course for course in courses
            if course["id"] != course_id
        ]

        # Save updated list
        success = write_courses(courses)

        if not success:
            return jsonify({
                "error": "Failed to delete course"
            }), 500

        return jsonify({
            "message": "Course deleted successfully"
        }), 200

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------------------------------------------
# Main Application Entry Point
# ---------------------------------------------------
if __name__ == "__main__":

    # Create JSON file automatically
    initialize_json_file()

    # Run Flask server
    app.run(debug=True)
