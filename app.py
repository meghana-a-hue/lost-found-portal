import mysql.connector
from flask import Flask, render_template, request, redirect, url_for
import os

# ===== MySQL connection =====
db = mysql.connector.connect(
    host="localhost",
    user="root",       
    password="root",   
    database="lost_found_portal" )
cursor = db.cursor()

app = Flask(__name__)

# ===== HOME PAGE =====
@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html')

# ===== REPORT LOST ITEM PAGE =====
@app.route('/report_lost', methods=['GET', 'POST'])
def report_lost():
    if request.method == 'POST':
        item_name = request.form['item_name']
        description = request.form['description']
        location = request.form['location']
        image = request.files.get('image')  
        filename = None

        # Save uploaded image if it exists
        if image and image.filename != "":
            filename = image.filename.replace(" ", "_")
            if not os.path.exists('static/uploads'): os.makedirs('static/uploads')
            image.save(os.path.join('static/uploads', filename))

        # Save form data to MySQL table 'items'
        sql = "INSERT INTO items (item_name, description, location, image_path) VALUES (%s, %s, %s, %s)"
        val = (item_name, description, location, filename)
        cursor.execute(sql, val)
        db.commit()

        return "Item submitted successfully!"  # or redirect to home/view page

    return render_template('report_lost.html')

# ===== VIEW SUBMITTED ITEMS =====
@app.route('/view_items')
def view_items():
    cursor.execute("SELECT item_name, description, location, image_path FROM items")
    items = cursor.fetchall()  # list of tuples
    print(items)
    return render_template('view_items.html', items=items)

# ===== ABOUT PAGE (OPTIONAL) =====
@app.route('/about')
def about():
    return render_template('about.html')

# ===== RUN APP =====
if __name__ == ('__main__'):
    app.run(debug=True)