from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data stored in memory (resets when the server restarts).
students = {
    1: {"id": 1, "name": "Ananya", "course": "Computer Science"},
    2: {"id": 2, "name": "Kavin", "course": "Information Technology"}
}
next_id = 3

@app.get("/")
def home():
    return jsonify({"message": "Student Management API is running"})

@app.get("/students")
def get_students():
    return jsonify(list(students.values())), 200

@app.get("/students/<int:student_id>")
def get_student(student_id):
    student = students.get(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student), 200

@app.post("/students")
def add_student():
    global next_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400
    name, course = data.get("name"), data.get("course")
    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "A non-empty name is required"}), 400
    if not isinstance(course, str) or not course.strip():
        return jsonify({"error": "A non-empty course is required"}), 400
    student = {"id": next_id, "name": name.strip(), "course": course.strip()}
    students[next_id] = student
    next_id += 1
    return jsonify(student), 201

@app.put("/students/<int:student_id>")
def update_student(student_id):
    student = students.get(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400
    name, course = data.get("name"), data.get("course")
    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "A non-empty name is required"}), 400
    if not isinstance(course, str) or not course.strip():
        return jsonify({"error": "A non-empty course is required"}), 400
    student["name"], student["course"] = name.strip(), course.strip()
    return jsonify(student), 200

@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    if student_id not in students:
        return jsonify({"error": "Student not found"}), 404
    del students[student_id]
    return jsonify({"message": "Student deleted successfully"}), 200

if __name__ == "__main__":
    app.run(debug=True)
