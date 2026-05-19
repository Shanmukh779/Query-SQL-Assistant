from flask import Flask, request, jsonify, send_from_directory
from ai import generate_sql
from db import execute_query

app = Flask(__name__)

try:
    from flask_cors import CORS

    CORS(app)  # Allow cross-origin requests when flask-cors is installed.
except ImportError:
    pass

@app.route('/', methods=['GET'])
def home():
    return send_from_directory('static', 'index.html')

@app.route('/query', methods=['POST'])
def query():
    """Main route - converts natural language to SQL and executes it"""
    try:
        # Step 1: Get question from request
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({
                "error": "Please provide a question in the request body"
            }), 400
        
        question = data['question']
        
        if not question.strip():
            return jsonify({
                "error": "Question cannot be empty"
            }), 400

        # Step 2: Send question to Anthropic AI to generate SQL
        sql = generate_sql(question)
        
        # Step 3: Execute SQL on PostgreSQL
        results = execute_query(sql)
        
        # Step 4: Return results
        return jsonify({
            "question": question,
            "sql": sql,
            "total_results": len(results),
            "data": results
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

@app.route('/students', methods=['GET'])
def get_all_students():
    """Bonus route - get all students directly"""
    try:
        results = execute_query("SELECT * FROM students")
        return jsonify({
            "total_results": len(results),
            "data": results
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Starting Query-to-SQL Assistant...")
    print("Server running on http://localhost:5000")
    app.run(debug=True, port=5000)
