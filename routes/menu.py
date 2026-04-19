from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from database.db_connection import db, Category, MenuItem

menu_bp = Blueprint('menu', __name__)

@menu_bp.route('/menu')
@login_required
def index():
    categories = Category.query.all()
    items = MenuItem.query.all()
    return render_template('menu.html', categories=categories, items=items)

@menu_bp.route('/menu/add_category', methods=['POST'])
@login_required
def add_category():
    name = request.form.get('category_name')
    if name:
        new_cat = Category(category_name=name)
        db.session.add(new_cat)
        db.session.commit()
        flash('Category added successfully!', 'success')
    return redirect(url_for('menu.index'))

@menu_bp.route('/menu/add_item', methods=['POST'])
@login_required
def add_item():
    name = request.form.get('item_name')
    price = request.form.get('price')
    category_id = request.form.get('category_id')
    
    if name and price and category_id:
        new_item = MenuItem(
            item_name=name, 
            price=float(price), 
            category_id=int(category_id)
        )
        db.session.add(new_item)
        db.session.commit()
        flash('Menu item added successfully!', 'success')
    return redirect(url_for('menu.index'))
