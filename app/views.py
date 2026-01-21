from flask import Blueprint, render_template


# Створюємо Blueprint для основних сторінок
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    # Можна перенаправити на пости або показати домашню сторінку
    # return render_template('home.html') 
    # АБО, якщо home.html немає, перенаправляємо на список постів:
    from flask import redirect, url_for
    return redirect(url_for('posts.get_posts'))

@main_bp.route('/about')
def about():
    return render_template('about.html', title="About")

# Якщо у вас була сторінка контактів з Lab 5:
from app.forms import ContactForm # Переконайтесь, що app/forms.py існує
@main_bp.route('/contact', methods=['GET', 'POST'])
def contacts():
    form = ContactForm()
    # ... (тут ваша логіка обробки форми з Lab 5) ...
    # Для спрощення поки що просто рендер:
    return render_template('contacts.html', title="Contact", form=form)