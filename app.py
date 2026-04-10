from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.secret_key = "secret_key_123" # Messages dikhane ke liye zaroori hai

# 1. Database Configuration (sqlite use kar rahe hain jo asaan hai)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 2. Database Model (Ye batata hai ke table kaisa dikhega)
class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    date = db.Column(db.String(20), nullable=False)

# 3. Database Table banana (Sirf pehli baar ke liye)
with app.app_context():
    db.create_all()

# 4. Main Page Route
@app.route('/')
def index():
    # Database se saare events nikal kar HTML ko dena
    all_events = Event.query.all()
    return render_template('index.html', events=all_events)

# 5. Form Submit hone ka Route
@app.route('/add_event', methods=['POST'])
def add_event():
    if request.method == 'POST':
        # Form se data uthana
        name = request.form['name']
        category = request.form['category']
        date = request.form['date']

        # Database mein naya event save karna
        new_event = Event(name=name, category=category, date=date)
        db.session.add(new_event)
        db.session.commit()

        flash("Event Successfully Add Ho Gaya!")
        return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)