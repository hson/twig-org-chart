import json
from flask import Flask, request

app = Flask(__name__)

@app.route('/employees')
def get_employees():
    with open('ombergsliden.json', 'r') as f:
        data = json.load(f)
    return json.dumps(data)

@app.route('/update_employees', methods=['POST'])
def update_employees():
    updated_data = request.get_json()
    with open('ombergsliden.json', 'w') as f:
        json.dump(updated_data, f, indent=2)
    return 'OK'

if __name__ == '__main__':
    app.run(debug=True, port=5001)
