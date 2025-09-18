from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from .models import User, Item
from . import db

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return redirect(url_for('main.login'))

@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        # 👇 Cette ligne est très importante
        user = User.query.filter_by(email=email, password=password).first()

        if user:
            session['user_id'] = user.id
            return redirect(url_for('main.dashboard'))
        
        flash('Identifiants incorrects.')
    return render_template('login.html')


@main.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('main.login'))
    items = Item.query.all()
    return render_template('dashboard.html', items=items)

@main.route('/add', methods=['GET', 'POST'])
def add_item():
    if request.method == 'POST':
        name = request.form['name']
        if name:
            item = Item(name=name)
            db.session.add(item)
            db.session.commit()
            return redirect(url_for('main.dashboard'))
        flash('Le champ est vide.')
    return render_template('add_item.html')
