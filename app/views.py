from flask import render_template, request, redirect, url_for, flash
from app import app
from app.forms import ContactForm # Імпортуємо нашу нову форму
import logging

# ... (інші імпорти та маршрут home) ...

@app.route('/contact', methods=['GET', 'POST']) # [cite: 277]
def contacts():
    form = ContactForm()
    
    # Перевірка: чи це POST запит і чи валідна форма [cite: 358]
    if form.validate_on_submit():
        # Отримуємо дані
        name = form.name.data
        email = form.email.data
        subject = form.subject.data
        message = form.message.data
        
        # Логування даних у файл 
        logging.info(f"Contact Form: User {name} ({email}) sent message on topic '{subject}': {message}")
        
        # Flash повідомлення [cite: 296]
        flash(f"Повідомлення від {name} успішно надіслано!", "success")
        
        # Post/Redirect/Get патерн [cite: 297]
        return redirect(url_for('contacts'))
    
    elif request.method == 'POST':
        # Якщо валідація не пройшла
        flash("Будь ласка, виправте помилки у формі.", "danger")
        logging.warning("Contact Form: Validation failed")

    return render_template('contacts.html', title="Контакти", form=form)