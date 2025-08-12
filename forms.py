from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class CourseEnrollmentForm(FlaskForm):
    student_name = StringField("Student Name", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    course = SelectField("Course", choices=[
        ("python", "Python Programming"),
        ("data", "Data Science"),
        ("web", "Web Development"),
        ("ai", "Artificial Intelligence")
    ], validators=[DataRequired()])
    age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=18, max=60)])
    submit = SubmitField("Enroll")
