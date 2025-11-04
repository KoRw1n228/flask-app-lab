from flask import render_template
from app import app # Імпортуємо наш додаток з __init__.py

# Головна сторінка (резюме)
@app.route('/')
def main():
    return render_template('resume.html', title="Головна / Резюме")

# Сторінка контактів
@app.route('/contacts')
def contacts():
    return render_template('contacts.html', title="Контакти")