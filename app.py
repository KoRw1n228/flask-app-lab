# From module flask import class Flask
# Додаємо render_template для роботи з HTML-шаблонами
from flask import Flask, render_template

# Construct an instance of Flask class for our webapp
app = Flask(__name__) 

# URL / to be handled by main() route handler
@app.route('/')
def main():
    # Замість 'Hello, world!' ми тепер повертаємо HTML-файл
    # Ми також передаємо змінну 'title' у шаблон
    return render_template('resume.html', title="Головна / Резюме")

# Додаємо новий маршрут для сторінки контактів
@app.route('/contacts')
def contacts():
    # Рендеримо шаблон контактів
    return render_template('contacts.html', title="Контакти")

if __name__ == '__main__':
    # Launch built-in web server and run this Flask webapp
    app.run(debug=True)