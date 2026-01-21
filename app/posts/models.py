from datetime import datetime
from app import db
from flask_login import UserMixin
class User(db.Model, UserMixin):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False)
    # email та password потрібні для логіну, додайте їх за потреби
    
    # Зв'язок: один юзер -> багато фільмів
    movies = db.relationship('Movie', back_populates='author')

class Movie(db.Model):
    __tablename__ = "movies"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    year = db.Column(db.Integer)

    # Зовнішній ключ
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    # Зворотній зв'язок
    author = db.relationship('User', back_populates='movies')
    
class Post(db.Model):
    __tablename__ = 'posts'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    content = db.Column(db.Text, nullable=False)
    posted = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Додаткові поля, які просить додати лаба пізніше (можна додати одразу) [cite: 322]
    category = db.Column(db.String(50), nullable=True) # Enum в SQLite складний, візьмемо String
    is_active = db.Column(db.Boolean, default=True)
    author = db.Column(db.String(20), default='Anonymous')

    def __repr__(self):
        return f"<Post(title='{self.title}')>"