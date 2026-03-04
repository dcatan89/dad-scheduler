from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///scheduler.db'
db = SQLAlchemy(app)

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    agent_name = db.Column(db.String(100), nullable=False)
    client_name = db.Column(db.String(100), nullable=False)
    service_type = db.Column(db.String(100), nullable=False)
    date_time = db.Column(db.DateTime, nullable=False)
    notes = db.Column(db.Text)

# Create the database
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    # This will be your dad's view to see upcoming clients
    appointments = Appointment.query.order_by(Appointment.date_time).all()
    return render_template('index.html', appointments=appointments)

@app.route('/request', methods=['GET', 'POST'])
def agent_form():
    if request.method == 'POST':
        new_appontment = Appointment(
            agent_name=request.form['agent_name'],
            client_name=request.form['client_name'],
            service_type=request.form['service'],
            date_time=datetime.strptime(request.form['date_time'], '%Y-%m-%dT%H:%M'),
            notes=request.form['notes']
        )
        db.session.add(new_appontment)
        db.session.commit()
        return "Success! Data sent to your Dad."
    return render_template('agent_form.html')

if __name__ == '__main__':
    app.run(debug=True)