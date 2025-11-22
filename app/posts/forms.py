from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, BooleanField, DateTimeLocalField, SubmitField
from wtforms.validators import DataRequired, Length
from datetime import datetime

class PostForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(min=2)])
    content = TextAreaField("Content", validators=[DataRequired()], render_kw={"rows": 5})
    category = SelectField('Category', choices=[('news', 'News'), ('tech', 'Tech'), ('other', 'Other')])
    is_active = BooleanField('Active Post')
    publish_date = DateTimeLocalField('Publish Date', format='%Y-%m-%dT%H:%M', default=datetime.now)
    submit = SubmitField("Save Post")