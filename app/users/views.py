from flask import request, redirect, url_for, render_template
from app.users import users_bp 
@users_bp.route("/hi/<string:name>")
def greetings(name):
    name_upper = name.upper()
    age = request.args.get("age", None) # Отримуємо 'age' з URL (?age=30)

    # Рендеримо шаблон 'users/hi.html' з папки 'app/users/templates/'
    return render_template("users/hi.html", name=name_upper, age=age)

# Маршрут /admin
@users_bp.route("/admin")
def admin():
    to_url = url_for("users.greetings", name="administrator", age=45)
    return redirect(to_url)