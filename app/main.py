from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/api/v1/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@app.route('/api/v1/data', methods=['POST'])
def process_data():
    data = request.get_json()
    
    # INTENTIONAL BUG: No structural validation checks. 
    # Throws an unhandled KeyError if payload is empty.
    user_input = data['input'] 
    
    return jsonify({"message": "Processed", "processed": user_input.upper()}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)