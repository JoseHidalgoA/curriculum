
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, FieldList, FormField, BooleanField, IntegerField
from wtforms.validators import DataRequired, Email, Length, Optional, NumberRange
from wtforms import Form as NoCsrfForm  # para subformularios sin CSRF

class SignupForm(FlaskForm):
    name = StringField('Nombre', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField('Contraseña', validators=[DataRequired(), Length(min=6)])
    submit = SubmitField('Registrarse')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    remember_me = BooleanField('Recuérdame')
    submit = SubmitField('Entrar')

class ExperienceForm(NoCsrfForm):
    company = StringField('Empresa', validators=[DataRequired()])
    position = StringField('Cargo', validators=[DataRequired()])
    start_date = StringField('Fecha inicio', validators=[Optional()])
    end_date = StringField('Fecha fin', validators=[Optional()])
    description = TextAreaField('Descripción', validators=[Optional()])

class EducationForm(NoCsrfForm):
    institution = StringField('Institución', validators=[DataRequired()])
    degree = StringField('Título', validators=[DataRequired()])
    start_date = StringField('Fecha inicio', validators=[Optional()])
    end_date = StringField('Fecha fin', validators=[Optional()])
    description = TextAreaField('Descripción', validators=[Optional()])

class SkillForm(NoCsrfForm):
    name = StringField('Habilidad', validators=[DataRequired()])
    level = IntegerField('Nivel (1-5)', validators=[DataRequired(), NumberRange(min=1, max=5)])

class CVForm(FlaskForm):
    full_name = StringField('Nombre completo', validators=[DataRequired()])
    title = StringField('Título profesional', validators=[Optional()])
    about_me = TextAreaField('Acerca de mí', validators=[Optional(), Length(max=1000)])
    experience = FieldList(FormField(ExperienceForm), min_entries=1, max_entries=10)
    education = FieldList(FormField(EducationForm), min_entries=1, max_entries=10)
    skills = FieldList(FormField(SkillForm), min_entries=1, max_entries=20)
    submit = SubmitField('Guardar CV')
