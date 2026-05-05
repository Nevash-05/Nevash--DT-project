import os

backend_files = {
    "backend/app.py": """from flask import Flask, jsonify
from flask_cors import CORS
from routes.expense_routes import expense_bp
from routes.goal_routes import goal_bp
from routes.simulator_routes import simulator_bp
from routes.health_routes import health_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(expense_bp, url_prefix='/api/expenses')
app.register_blueprint(goal_bp, url_prefix='/api/goals')
app.register_blueprint(simulator_bp, url_prefix='/api/simulator')
app.register_blueprint(health_bp, url_prefix='/api/health')

@app.route('/')
def home():
    return jsonify({"status": "healthy", "message": "Pay Tracker API Running"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
""",
    "backend/routes/__init__.py": "",
    "backend/routes/expense_routes.py": """from flask import Blueprint, jsonify, request

expense_bp = Blueprint('expense', __name__)

@expense_bp.route('/', methods=['GET', 'POST'])
def manage_expenses():
    if request.method == 'GET':
        return jsonify({"expenses": []})
    if request.method == 'POST':
        data = request.json
        return jsonify({"message": "Expense added", "expense": data}), 201
""",
    "backend/routes/goal_routes.py": """from flask import Blueprint, jsonify, request

goal_bp = Blueprint('goal', __name__)

@goal_bp.route('/', methods=['GET', 'POST'])
def manage_goals():
    if request.method == 'GET':
        return jsonify({"goals": []})
    if request.method == 'POST':
        data = request.json
        return jsonify({"message": "Goal added", "goal": data}), 201
""",
    "backend/routes/simulator_routes.py": """from flask import Blueprint, jsonify, request

simulator_bp = Blueprint('simulator', __name__)

@simulator_bp.route('/simulate', methods=['POST'])
def simulate():
    data = request.json
    amount = data.get('amount', 0)
    return jsonify({
        "savings_impact": -amount,
        "goal_delay_months": amount // 5000,
        "risk_alert": "High Risk" if amount > 50000 else "Low Risk"
    })
""",
    "backend/routes/health_routes.py": """from flask import Blueprint, jsonify

health_bp = Blueprint('health', __name__)

@health_bp.route('/score', methods=['GET'])
def get_score():
    return jsonify({
        "score": 85,
        "factors": {"savings_ratio": 20, "spending_control": "Good"}
    })
""",
    "backend/models/__init__.py": "",
    "backend/models/user_model.py": "# User Model Placeholder",
    "backend/models/expense_model.py": "# Expense Model Placeholder",
    "backend/models/goal_model.py": "# Goal Model Placeholder",
    "backend/services/__init__.py": "",
    "backend/services/finance_engine.py": "# Finance Engine Logic Placeholder\ndef calculate_health_score(data):\n    return 85\n",
    "backend/requirements.txt": "Flask==3.0.0\\nFlask-Cors==4.0.0\\nSQLAlchemy==2.0.23\\nsupabase==2.3.4\\npython-dotenv==1.0.0",
}

for path, content in backend_files.items():
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)

frontend_files = {
    "frontend/src/services/api.js": """import axios from 'axios';

const api = axios.create({
    baseURL: 'http://10.0.2.2:5000/api', // Android Emulator Localhost
});

export default api;
""",
    "frontend/src/services/storage.js": """import AsyncStorage from '@react-native-async-storage/async-storage';

export const storeData = async (key, value) => {
    try {
        const jsonValue = JSON.stringify(value);
        await AsyncStorage.setItem(key, jsonValue);
    } catch (e) {
        console.error("Error storing data", e);
    }
};

export const getData = async (key) => {
    try {
        const jsonValue = await AsyncStorage.getItem(key);
        return jsonValue != null ? JSON.parse(jsonValue) : null;
    } catch (e) {
        console.error("Error retrieving data", e);
    }
};
""",
}

for path, content in frontend_files.items():
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)

print("Scaffold complete!")
