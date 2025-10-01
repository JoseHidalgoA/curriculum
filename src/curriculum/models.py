# src/curriculum/models.py
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

users = []   # lista de usuarios (en memoria)
cvs = []     # lista de CVs (en memoria)

def _next_user_id():
    return len(users) + 1

class User(UserMixin):
    def __init__(self, name, email, password=None, is_admin=False):
        self.id = str(_next_user_id())   # id como string (Flask-Login espera id)
        self.name = name
        self.email = email
        self.password_hash = ''
        if password:
            self.set_password(password)
        self.is_admin = is_admin

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.email}>'

def get_user(email):
    for u in users:
        if u.email == email:
            return u
    return None

def get_user_by_id(user_id):
    for u in users:
        if str(u.id) == str(user_id):
            return u
    return None

class CV:
    def __init__(self, cv_id, user_id, full_name, title, about_me, experience=None, education=None, skills=None):
        self.id = int(cv_id)
        self.user_id = str(user_id)
        self.full_name = full_name
        self.title = title
        self.about_me = about_me
        self.experience = experience or []
        self.education = education or []
        self.skills = skills or []

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'full_name': self.full_name,
            'title': self.title,
            'about_me': self.about_me,
            'experience': self.experience,
            'education': self.education,
            'skills': self.skills
        }

def get_cv_by_user_id(user_id):
    for cv in cvs:
        if str(cv.user_id) == str(user_id):
            return cv
    return None

def get_cv_by_id(cv_id):
    for cv in cvs:
        if int(cv.id) == int(cv_id):
            return cv
    return None
