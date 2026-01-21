from flask import Blueprint, render_template, redirect, url_for, flash
from app import db
from .models import Movie, User, Tag, Genre
from .forms import MovieForm

# Створюємо Blueprint
movies_bp = Blueprint('movies', __name__, template_folder='templates')
@movies_bp.route('/create', methods=['GET', 'POST'])
def create_movie():
    form = MovieForm()
    
    form.user_id.choices = [(u.id, u.username) for u in User.query.all()]

    if form.validate_on_submit():
        new_movie = Movie(
            title=form.title.data,
            user_id=form.user_id.data  # Зберігаємо ID обраного юзера
        )
        db.session.add(new_movie)
        db.session.commit()
        return redirect(url_for('movies.index'))
    
    return render_template('movies/create.html', form=form)
# 1. Головна сторінка (Список фільмів)
@movies_bp.route('/', methods=['GET'])
def index():
    movies = Movie.query.all()
    return render_template('movies/index.html', movies=movies)

# 2. Сторінка створення фільму
@movies_bp.route('/create', methods=['GET', 'POST'])
def create():
    form = MovieForm()
    
   
    form.user_id.choices = [(u.id, u.username) for u in User.query.all()]
    
    
    if hasattr(form, 'tags'):
        form.tags.choices = [(t.id, t.name) for t in Tag.query.all()]

   
    if form.validate_on_submit():
        new_movie = Movie(
            title=form.title.data,
            description=form.description.data,
            user_id=form.user_id.data  # Зберігаємо ID обраного юзера
        )
        
        
        if hasattr(form, 'tags') and form.tags.data:
            selected_tags = Tag.query.filter(Tag.id.in_(form.tags.data)).all()
            new_movie.tags.extend(selected_tags)

        db.session.add(new_movie)
        db.session.commit()
        flash('Фільм успішно додано!', 'success')
        return redirect(url_for('movies.index'))
    
    return render_template('movies/create.html', form=form)

# 3. Інші сторінки (About, Contact)
@movies_bp.route('/about')
def about():
    return render_template('about.html')