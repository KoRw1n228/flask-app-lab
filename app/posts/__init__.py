from flask import Blueprint

# 1. Спочатку створюємо Blueprint
posts_bp = Blueprint('posts', __name__, template_folder='templates', static_folder='static')

# 2. І тільки ПІСЛЯ цього імпортуємо views
from app.posts import views