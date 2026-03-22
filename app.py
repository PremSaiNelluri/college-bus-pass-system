from flask import Flask, render_template, request, redirect, url_for, session
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'collegebuspass2026'

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

applications = []

routes_list = [
    {"name": "Route A: Vijayawada Central → College", "time": "7:00 AM", "fare": "₹500/semester", "desc": "Daily pickup from city center, covers all major stops."},
    {"name": "Route B: Guntur → College", "time": "6:30 AM", "fare": "₹600/semester", "desc": "Express route for Guntur students, limited stops."},
    {"name": "Route C: Hostel Block-1 → Campus", "time": "8:00 AM", "fare": "₹300/semester", "desc": "Internal shuttle for hostel residents."},
    {"name": "Route D: Auto Nagar → College", "time": "7:30 AM", "fare": "₹450/semester", "desc": "Covers industrial area and Auto Nagar."},
    {"name": "Route E: Benz Circle → College", "time": "7:15 AM", "fare": "₹550/semester", "desc": "Fastest route from city heart."}
]

@app.route('/')
def home():
    return render_template('index.html', routes=routes_list)

@app.route('/apply')
def apply_form():
    selected_route = request.args.get('route')
    return render_template('apply.html', routes=routes_list, selected_route=selected_route)

@app.route('/submit', methods=['POST'])
def submit():
    # Handle photo upload
    photo_filename = "default.jpg"
    if 'photo' in request.files:
        file = request.files['photo']
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            photo_filename = filename

    data = {
        'name': request.form['name'],
        'roll_no': request.form['roll_no'],
        'email': request.form['email'],
        'mobile': request.form['mobile'],
        'route': request.form['route'],
        'semester': request.form['semester'],
        'photo': photo_filename
    }
    applications.append(data)
    session['current_pass'] = data
    return redirect(url_for('success'))

@app.route('/success')
def success():
    data = session.get('current_pass')
    return render_template('success.html', pass_data=data) if data else redirect(url_for('home'))

@app.route('/my_passes')
def my_passes():
    return render_template('my_passes.html', applications=applications)

if __name__ == '__main__':
    app.run(debug=True)