from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movies.db'

db = SQLAlchemy(app)


class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))


@app.route('/')
def home():

    movies = Movie.query.all()

    text = ""

    for movie in movies:
        text += f"{movie.title}<br>"

    return text


@app.route('/add/<title>')
def add(title):

    movie = Movie(title=title)

    db.session.add(movie)
    db.session.commit()

    return "Movie Added"


if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)
