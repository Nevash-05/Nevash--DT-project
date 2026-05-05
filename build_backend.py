import os

backend_dir = r"d:\Project DT\backend"

files = {
    "requirements.txt": """Flask==3.0.0
Flask-Cors==4.0.0
Flask-SQLAlchemy==3.1.1
Flask-Migrate==4.0.5
marshmallow==3.20.1
python-dotenv==1.0.0
supabase==2.3.4
""",
    ".env": """# Supabase Credentials (optional, will fallback to sqlite if empty)
SUPABASE_URL=
SUPABASE_KEY=

# Local DB Config
DATABASE_URL=sqlite:///finsync.db
SECRET_KEY=supersecretkey123
""",
    "config.py": """import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default_secret')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Try supabase first, fallback to sqlite
    SUPABASE_URL = os.environ.get('SUPABASE_URL')
    SUPABASE_KEY = os.environ.get('SUPABASE_KEY')
    
    if SUPABASE_URL and SUPABASE_KEY:
        # If user provides a direct postgres connection string in DATABASE_URL, use it.
        # Otherwise, this is just a placeholder logic, usually we use supabase-py or postgres.
        pass
        
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///finsync.db')
""",
    "app.py": """from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from models import db
from flask_migrate import Migrate

from routes.auth_routes import auth_bp
from routes.expense_routes import expense_bp
from routes.goal_routes import goal_bp
from routes.dashboard_routes import dashboard_bp
from routes.analytics_routes import analytics_bp
from routes.profile_routes import profile_bp
from routes.scheme_routes import scheme_bp
from routes.simulator_routes import simulator_bp

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)
db.init_app(app)
migrate = Migrate(app, db)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(expense_bp, url_prefix='/api/expenses')
app.register_blueprint(goal_bp, url_prefix='/api/goals')
app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')
app.register_blueprint(analytics_bp, url_prefix='/api/analytics')
app.register_blueprint(profile_bp, url_prefix='/api/profile')
app.register_blueprint(scheme_bp, url_prefix='/api/schemes')
app.register_blueprint(simulator_bp, url_prefix='/api/simulator')
app.register_blueprint(simulator_bp, name='simulator_alloc', url_prefix='/api/income') # workaround to map income endpoint

@app.route('/')
def home():
    return jsonify({"status": "healthy", "message": "FinSync API Running"})

@app.before_request
def create_tables():
    pass

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Insert default schemes
        from models.bank_scheme_model import BankScheme
        if not BankScheme.query.first():
            schemes = [
                BankScheme(name="Fixed Deposit", interest_rate=7.0, min_investment=1000, description="Safe and steady returns", risk_level="Low"),
                BankScheme(name="Public Provident Fund", interest_rate=7.1, min_investment=500, description="Long term tax savings", risk_level="Low"),
                BankScheme(name="Recurring Deposit", interest_rate=6.5, min_investment=100, description="Monthly fixed savings", risk_level="Low"),
                BankScheme(name="National Savings Certificate", interest_rate=7.7, min_investment=1000, description="Govt backed savings", risk_level="Low")
            ]
            db.session.bulk_save_objects(schemes)
            db.session.commit()
    app.run(debug=True, port=5000)
""",
    "models/__init__.py": """from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
""",
    "models/user_model.py": """from . import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    age = db.Column(db.Integer)
    life_stage = db.Column(db.String(50))
    monthly_income = db.Column(db.Float, default=0.0)
    risk_level = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
""",
    "models/expense_model.py": """from . import db
from datetime import datetime

class Expense(db.Model):
    __tablename__ = 'expenses'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    note = db.Column(db.String(200))
""",
    "models/goal_model.py": """from . import db
from datetime import datetime

class Goal(db.Model):
    __tablename__ = 'goals'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    goal_name = db.Column(db.String(100), nullable=False)
    target_amount = db.Column(db.Float, nullable=False)
    saved_amount = db.Column(db.Float, default=0.0)
    deadline_months = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
""",
    "models/financial_model.py": """from . import db

class FinancialSnapshot(db.Model):
    __tablename__ = 'financial_snapshots'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    income = db.Column(db.Float, default=0.0)
    expenses = db.Column(db.Float, default=0.0)
    savings = db.Column(db.Float, default=0.0)
    health_score = db.Column(db.Integer, default=0)
""",
    "models/bank_scheme_model.py": """from . import db

class BankScheme(db.Model):
    __tablename__ = 'bank_schemes'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    interest_rate = db.Column(db.Float, nullable=False)
    min_investment = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    risk_level = db.Column(db.String(20))
""",
    "routes/__init__.py": "",
    "routes/auth_routes.py": """from flask import Blueprint, request, jsonify
from models import db
from models.user_model import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    user = User(
        name=data.get('name'),
        email=data.get('email'),
        phone=data.get('phone'),
        age=data.get('age'),
        life_stage=data.get('life_stage'),
        monthly_income=data.get('monthly_income', 0),
        risk_level=data.get('risk_level')
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User registered successfully", "user_id": user.id}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(email=data.get('email')).first()
    if user:
        return jsonify({"message": "Login successful", "user_id": user.id}), 200
    return jsonify({"error": "User not found"}), 404
""",
    "routes/expense_routes.py": """from flask import Blueprint, request, jsonify
from models import db
from models.expense_model import Expense

expense_bp = Blueprint('expense', __name__)

@expense_bp.route('/', methods=['GET'])
def get_expenses():
    user_id = request.args.get('user_id', 1) # Default to 1 for simplicity
    expenses = Expense.query.filter_by(user_id=user_id).all()
    res = [{"id": e.id, "category": e.category, "amount": e.amount, "note": e.note, "date": e.date} for e in expenses]
    return jsonify(res)

@expense_bp.route('/', methods=['POST'])
def add_expense():
    data = request.json
    e = Expense(
        user_id=data.get('user_id', 1),
        category=data.get('category'),
        amount=data.get('amount'),
        note=data.get('note')
    )
    db.session.add(e)
    db.session.commit()
    return jsonify({"message": "Expense added successfully"}), 201

@expense_bp.route('/<int:id>', methods=['PUT'])
def update_expense(id):
    data = request.json
    e = Expense.query.get_or_404(id)
    e.category = data.get('category', e.category)
    e.amount = data.get('amount', e.amount)
    e.note = data.get('note', e.note)
    db.session.commit()
    return jsonify({"message": "Expense updated"})

@expense_bp.route('/<int:id>', methods=['DELETE'])
def delete_expense(id):
    e = Expense.query.get_or_404(id)
    db.session.delete(e)
    db.session.commit()
    return jsonify({"message": "Expense deleted"})
""",
    "routes/goal_routes.py": """from flask import Blueprint, request, jsonify
from models import db
from models.goal_model import Goal

goal_bp = Blueprint('goal', __name__)

@goal_bp.route('/', methods=['GET'])
def get_goals():
    user_id = request.args.get('user_id', 1)
    goals = Goal.query.filter_by(user_id=user_id).all()
    res = []
    for g in goals:
        progress = (g.saved_amount / g.target_amount) * 100 if g.target_amount > 0 else 0
        res.append({
            "id": g.id,
            "goal_name": g.goal_name,
            "target_amount": g.target_amount,
            "saved_amount": g.saved_amount,
            "progress_percentage": round(progress, 2),
            "remaining_amount": max(0, g.target_amount - g.saved_amount)
        })
    return jsonify(res)

@goal_bp.route('/', methods=['POST'])
def add_goal():
    data = request.json
    g = Goal(
        user_id=data.get('user_id', 1),
        goal_name=data.get('goal_name'),
        target_amount=data.get('target_amount'),
        saved_amount=data.get('saved_amount', 0),
        deadline_months=data.get('deadline_months')
    )
    db.session.add(g)
    db.session.commit()
    return jsonify({"message": "Goal added"}), 201

@goal_bp.route('/<int:id>', methods=['PUT'])
def update_goal(id):
    data = request.json
    g = Goal.query.get_or_404(id)
    g.saved_amount += data.get('added_amount', 0)
    db.session.commit()
    return jsonify({"message": "Goal updated"})
""",
    "routes/dashboard_routes.py": """from flask import Blueprint, request, jsonify
from models.financial_model import FinancialSnapshot
from models.expense_model import Expense
from models.user_model import User
from services.financial_health_service import calculate_health_score
from services.habit_suggestion_service import get_suggestions

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/summary', methods=['GET'])
def get_summary():
    user_id = request.args.get('user_id', 1)
    user = User.query.get(user_id)
    budget = user.monthly_income if user else 50000
    
    expenses = Expense.query.filter_by(user_id=user_id).all()
    total_exp = sum([e.amount for e in expenses])
    savings = max(0, budget - total_exp)
    
    health = calculate_health_score(budget, total_exp, savings, 0)
    suggestions = get_suggestions(expenses)

    return jsonify({
        "account_balance": savings, # simplified
        "monthly_income": budget,
        "monthly_expenses": total_exp,
        "savings": savings,
        "financial_health_score": health["score"],
        "suggestions": suggestions
    })
""",
    "routes/analytics_routes.py": """from flask import Blueprint, jsonify

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/spending-trend', methods=['GET'])
def spending_trend():
    # Mock data for demonstration
    res = [
        {"month":"Jan", "amount":65000},
        {"month":"Feb", "amount":72000},
        {"month":"Mar", "amount":68000}
    ]
    return jsonify(res)

@analytics_bp.route('/savings-growth', methods=['GET'])
def savings_growth():
    res = [
        {"month":"Jan", "amount":5000},
        {"month":"Feb", "amount":8000},
        {"month":"Mar", "amount":12000}
    ]
    return jsonify(res)
""",
    "routes/profile_routes.py": """from flask import Blueprint, request, jsonify
from models.user_model import User
from models import db

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/', methods=['GET'])
def get_profile():
    user_id = request.args.get('user_id', 1)
    user = User.query.get(user_id)
    if user:
        return jsonify({"name": user.name, "email": user.email, "life_stage": user.life_stage, "income": user.monthly_income})
    return jsonify({"error": "User not found"}), 404
""",
    "routes/scheme_routes.py": """from flask import Blueprint, jsonify
from models.bank_scheme_model import BankScheme

scheme_bp = Blueprint('scheme', __name__)

@scheme_bp.route('/', methods=['GET'])
def get_schemes():
    schemes = BankScheme.query.all()
    res = [{"name": s.name, "interest_rate": s.interest_rate, "min_investment": s.min_investment, "description": s.description, "risk_level": s.risk_level} for s in schemes]
    return jsonify(res)
""",
    "routes/simulator_routes.py": """from flask import Blueprint, request, jsonify

simulator_bp = Blueprint('simulator', __name__)

@simulator_bp.route('/purchase-impact', methods=['POST'])
def purchase_impact():
    data = request.json
    amount = data.get('purchase_amount', 0)
    
    goal_delay = amount // 10000 # Dummy calculation
    risk_warning = "HIGH" if amount > 50000 else "LOW"
    
    return jsonify({
        "new_savings": max(0, 50000 - amount), # assuming dummy 50k savings
        "goal_delay_months": goal_delay,
        "risk_warning": risk_warning
    })

@simulator_bp.route('/allocation', methods=['POST'])
def income_allocation():
    data = request.json
    income = data.get('monthly_income', 0)
    return jsonify({
        "expenses": income * 0.5,
        "savings": income * 0.2,
        "investments": income * 0.1,
        "emergency_fund": income * 0.1,
        "personal_use": income * 0.1
    })
""",
    "services/__init__.py": "",
    "services/financial_health_service.py": """def calculate_health_score(income, expenses, savings, goal_progress):
    score = 0
    if income == 0: return {"score": 0, "status": "Poor", "suggestions": []}
    
    savings_ratio = savings / income
    expense_ratio = expenses / income
    
    if savings_ratio > 0.3: score += 25
    if expense_ratio < 0.6: score += 25
    if goal_progress > 50: score += 25
    score += 25 # Assuming emergency fund is good for now
    
    status = "Poor"
    if score >= 75: status = "Excellent"
    elif score >= 50: status = "Good"
    elif score >= 25: status = "Average"
    
    return {
        "score": score,
        "status": status,
        "suggestions": ["Save more!"] if score < 75 else ["Great job!"]
    }
""",
    "services/savings_allocator.py": """# Placeholder""",
    "services/emergency_risk_service.py": """def calculate_emergency_risk(savings, monthly_expenses):
    if monthly_expenses == 0: return {"months_user_can_survive": 999, "risk_level": "LOW"}
    months = savings / monthly_expenses
    risk = "HIGH"
    if months > 6: risk = "LOW"
    elif months > 3: risk = "MEDIUM"
    return {"months_user_can_survive": months, "risk_level": risk}
""",
    "services/goal_planner.py": """# Placeholder""",
    "services/habit_suggestion_service.py": """def get_suggestions(expenses):
    return ["Reduce food delivery by 1 time per week -> save 2000/month"]
""",
    "utils/__init__.py": "",
    "utils/calculations.py": """# Placeholder"""
}

for path, content in files.items():
    full_path = os.path.join(backend_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Backend generation complete!")
