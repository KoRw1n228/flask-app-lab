from flask import render_template, redirect, url_for, flash, session, request
from app.users import users_bp
from app.users.forms import LoginForm # Імпорт форми
import logging

@users_bp.route('/login', methods=['GET', 'POST']) # [cite: 341]
def login():
    # Якщо користувач вже в сесії, перенаправляємо на "профіль" (наприклад, info сторінку)
    if 'username' in session:
        return redirect(url_for('users.greetings', name=session['username']))

    form = LoginForm()
    
    if form.validate_on_submit(): # [cite: 358]
        # Імітація перевірки пароля (в реальності тут має бути БД)
        # Для тесту: ім'я будь-яке, пароль має бути коректної довжини
        
        username = form.username.data
        remember = form.remember.data
        
        # Збереження в сесію [cite: 359]
        session['username'] = username
        
        msg = f"Ви успішно увійшли, {username}."
        if remember:
            msg += " (Опція 'Запам'ятати' активована)" # [cite: 359]
            
        flash(msg, "success")
        logging.info(f"Login: User {username} logged in.")
        
        # Перенаправлення на сторінку greeting або admin з Lab 3
        return redirect(url_for('users.greetings', name=username))
        
    elif request.method == 'POST':
        flash("Помилка входу. Перевірте дані.", "danger") # [cite: 360]
        logging.warning("Login: Failed attempt.")

    return render_template('users/login.html', form=form)