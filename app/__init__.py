from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt  # <--- Додано

db = SQLAlchemy()
migrate = Migrate()
bcrypt = Bcrypt()  # <--- Ініціалізація Bcrypt
login_manager = LoginManager()
login_manager.login_view = 'auth.login' # Якщо юзер не увійшов, кидаємо його сюди
login_manager.login_message_category = 'info'

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'secret_key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)       # <--- Підключення до app
    login_manager.init_app(app) # <--- Підключення до app

    # Реєстрація Blueprint Фільмів
    from app.movies_bp.views import movies_bp
    app.register_blueprint(movies_bp, url_prefix='/movies')

    # Реєстрація Blueprint Авторизації (ми створимо його далі)
    from app.auth_bp.views import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    @app.route('/')
    def home():
        return redirect(url_for('movies.index'))

    return app