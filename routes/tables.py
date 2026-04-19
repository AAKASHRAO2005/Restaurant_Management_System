from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from database.db_connection import db, Table

tables_bp = Blueprint('tables', __name__)

@tables_bp.route('/tables')
@login_required
def index():
    tables = Table.query.all()
    return render_template('tables.html', tables=tables)

@tables_bp.route('/tables/add', methods=['POST'])
@login_required
def add():
    table_number = request.form.get('table_number')
    capacity = request.form.get('capacity')
    
    if table_number and capacity:
        new_table = Table(table_number=table_number, capacity=int(capacity))
        db.session.add(new_table)
        db.session.commit()
        flash('Table added successfully!', 'success')
    return redirect(url_for('tables.index'))

@tables_bp.route('/tables/update_status/<int:table_id>', methods=['POST'])
@login_required
def update_status(table_id):
    table = db.session.get(Table, table_id)
    if table:
        new_status = request.form.get('status')
        table.status = new_status
        db.session.commit()
        flash('Table status updated!', 'success')
    return redirect(url_for('tables.index'))
