from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SelectMultipleField, SubmitField
from wtforms.validators import DataRequired

class MovieForm(FlaskForm):
    title = StringField('Назва', validators=[DataRequired()])
    description = TextAreaField('Опис')
    
    # Поле вибору одного автора (Dropdown)
    user_id = SelectField('Автор', coerce=int)
    
    # Поле вибору багатьох тегів (Ctrl+Click)
    tags = SelectMultipleField('Теги', coerce=int)
    
    submit = SubmitField('Зберегти')