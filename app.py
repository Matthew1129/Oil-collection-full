from flask import Flask, render_template, request, redirect, url_for, session
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# In-memory data (replace with database in production)
users = {
    'admin': {'password': 'admin123', 'role': 'admin'},
    'driver1': {'password': 'driver123', 'role': 'driver'}
}

restaurants = []
pickups = []

@app.route('/')
def index():
    if 'username' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = users.get(username)
        if user and user['password'] == password:
            session['username'] = username
            session['role'] = user['role']
            return redirect(url_for('dashboard'))
        return "Invalid credentials", 401
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', user=session['username'], role=session['role'])

@app.route('/restaurants')
def view_restaurants():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('restaurants.html', restaurants=restaurants)

@app.route('/add_restaurant', methods=['POST'])
def add_restaurant():
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    restaurant = {
        'name': request.form['name'],
        'address': request.form['address'],
        'city': request.form['city'],
        'state': request.form['state']
    }
    restaurants.append(restaurant)
    return redirect(url_for('view_restaurants'))

@app.route('/log_pickup', methods=['POST'])
def log_pickup():
    if 'username' not in session:
        return redirect(url_for('login'))
    pickup = {
        'restaurant': request.form['restaurant'],
        'gallons': request.form['gallons'],
        'date': datetime.now().strftime('%Y-%m-%d'),
        'driver': session['username']
    }
    pickups.append(pickup)
    return redirect(url_for('dashboard'))

@app.route('/report')
def report():
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    return render_template('report.html', pickups=pickups)

@app.route('/optimize_route')
def optimize_route():
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    # TODO: Integrate Google Maps Distance Matrix API here
    return "Route optimization logic will appear here (API-ready)"

if __name__ == '__main__':
    app.run(debug=True)