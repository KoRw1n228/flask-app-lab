from app import db, login_manager
from flask_login import UserMixin
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
# Таблиця для зв'язку Many-to-Many
movie_tags = db.Table('movie_tags',
    db.Column('movie_id', db.Integer, db.ForeignKey('movies.id')),
    db.Column('tag_id', db.Integer, db.ForeignKey('tags.id'))
)

class User(db.Model, UserMixin):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)  # <--- ЦЕЙ РЯДОК ВАЖЛИВИЙ
    username = db.Column(db.String(50), nullable=False)
    movies = db.relationship('Movie', back_populates='author')

class Tag(db.Model):
    __tablename__ = 'tags'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    
    def __repr__(self):
        return self.name

class Genre(db.Model):
    __tablename__ = 'genres'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)

    def __repr__(self):
        return self.name

class Movie(db.Model):
    __tablename__ = "movies"
    # Обов'язково перевірте, чи є цей рядок у вашому файлі:
    id = db.Column(db.Integer, primary_key=True) 
    
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    author = db.relationship('User', back_populates='movies')
    
    tags = db.relationship('Tag', secondary=movie_tags, backref='movies')