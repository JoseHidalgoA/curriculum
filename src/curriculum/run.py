
from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
import models, forms

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev'  # cámbialo por una variable de entorno en producción

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return models.get_user_by_id(user_id)

@app.route('/')
def index():
    return render_template('index.html', cvs=models.cvs)

@app.route('/signup/', methods=['GET','POST'])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = forms.SignupForm()
    if form.validate_on_submit():
        if models.get_user(form.email.data):
            flash('Email ya registrado')
            return redirect(url_for('signup'))
        new_user = models.User(form.name.data, form.email.data, form.password.data)
        models.users.append(new_user)
        login_user(new_user)
        flash('Registro exitoso')
        return redirect(url_for('index'))
    return render_template('admin/signup_form.html', form=form)

@app.route('/login', methods=['GET','POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = forms.LoginForm()
    if form.validate_on_submit():
        user = models.get_user(form.email.data)
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            flash('Has iniciado sesión')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('index'))
        flash('Credenciales inválidas', 'error')
    return render_template('login_form.html', form=form)

@app.route('/logout')
def logout():
    logout_user()
    flash('Sesión cerrada')
    return redirect(url_for('index'))

@app.route('/cv/<int:cv_id>')
def view_cv(cv_id):
    cv = models.get_cv_by_id(cv_id)
    if not cv:
        return 'CV no encontrado', 404
    return render_template('cv_view.html', cv=cv)

@app.route('/cv/create', methods=['GET','POST'])
@login_required
def create_cv():
    existing = models.get_cv_by_user_id(current_user.id)
    if existing:
        flash('Ya tienes un CV. Puedes editarlo.')
        return redirect(url_for('edit_cv'))
    form = forms.CVForm()
    if form.validate_on_submit():
        cv_id = len(models.cvs) + 1
        cv = models.CV(
            cv_id,
            current_user.id,
            form.full_name.data,
            form.title.data,
            form.about_me.data,
            experience=form.experience.data,
            education=form.education.data,
            skills=form.skills.data
        )
        models.cvs.append(cv)
        flash('CV creado')
        return redirect(url_for('view_cv', cv_id=cv_id))
    return render_template('admin/cv_form.html', form=form, is_new=True)

@app.route('/cv/edit', methods=['GET','POST'])
@login_required
def edit_cv():
    cv = models.get_cv_by_user_id(current_user.id)
    if not cv:
        flash('No tienes CV. Crea uno primero.')
        return redirect(url_for('create_cv'))
    form = forms.CVForm()
    if request.method == 'GET':
        form.full_name.data = cv.full_name
        form.title.data = cv.title
        form.about_me.data = cv.about_me
        # rellenar listas
        form.experience.entries = []
        for e in cv.experience:
            form.experience.append_entry(e)
        form.education.entries = []
        for ed in cv.education:
            form.education.append_entry(ed)
        form.skills.entries = []
        for s in cv.skills:
            form.skills.append_entry(s)
    if form.validate_on_submit():
        cv.full_name = form.full_name.data
        cv.title = form.title.data
        cv.about_me = form.about_me.data
        cv.experience = form.experience.data
        cv.education = form.education.data
        cv.skills = form.skills.data
        flash('CV actualizado')
        return redirect(url_for('view_cv', cv_id=cv.id))
    return render_template('admin/cv_form.html', form=form, is_new=False)

# API REST
@app.route('/api/cvs', methods=['GET'])
def api_get_cvs():
    return jsonify([cv.to_dict() for cv in models.cvs])

@app.route('/api/cvs/<int:cv_id>', methods=['GET'])
def api_get_cv(cv_id):
    cv = models.get_cv_by_id(cv_id)
    if not cv:
        return jsonify({'error': 'CV not found'}), 404
    return jsonify(cv.to_dict())

if __name__ == '__main__':
    app.run(debug=True)
