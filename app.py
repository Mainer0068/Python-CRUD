# from flask import Flask
# app = Flask(__name__)
# @app.route('/')
# def Index():
#     return "IDK Man, I'm just here"

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
from dotenv import load_dotenv
import os

app = Flask(__name__)

app.secret_key = '11m/s'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///something.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Color(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    color = db.Column(db.Integer, nullable=False)
    shape = db.Column(db.Text)
    name = db.Column(db.Text)
    why = db.Column(db.Text)


# class Shape(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.Text)
# class favoriteColor(db.model):
#     id = db.Column(db.Text)


with app.app_context():
    db.create_all()

# feedbacks = Feedback.query.filter(
#     Feedback.rating <= 3,
#     Feedback.feedback.isnot(None),
#     Feedback.feedback != ""
# ).all()

# @app.route('/add_shape')
# def add_shape():
#     return 'shape added'

# @app.route('/add_name')
# def add_name():
#     return 'Nice name!'

# @app.route('/add_why')
# def add_why():
#     return 'Good Reason!'


@app.route('/add_color', methods=['GET', 'POST'])
def add_color():
    if request.method == 'POST':
        color = request.form.get('color')
        shape = request.form.get('shape')
        name = request.form.get('name')
        why = request.form.get('why')
        if not color or not shape:
            flash("Color and Shape required!")

        new_color = Color(color=color, shape=shape, name=name, why=why)

        db.session.add(new_color)
        db.session.commit()
        flash("Nice Color and Shape")
    return render_template('add_color.html')

@app.route('/colors')
def show_colors():
    colors = Color.query.all()
    return render_template('colors.html', colors=colors)

@app.route('/update_colors/<int:id>', methods= ['GET', 'POST'])
def update_color(id):
    color = Color.query.get_or_404(id)
    if request.method == 'POST':
        color.color = request.form.get('color')
        color.shape = request.form.get('shape')
        color.name = request.form.get('name')
        color.why = request.form.get('why')
        db.session.commit()
        flash("Shapes and Colors Changed Successfully!", "Yippee!")
        return redirect(url_for('home'))
    return render_template('update_color.html', color=color)

@app.route('/delete_colors/<int:id>')
def delete_colors(id):
    color = Color.query.get_or_404(id)
    db.session.delete(color)
    db.session.commit()
    flash("Shapes and Colors Deleted :(", "You deleted the colors...")
    return redirect(url_for('home'))
if __name__ == "__main__":
    app.run(debug=True)

@app.route('/')
def home():
    return render_template('index.html')
