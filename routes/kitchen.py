from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from database.db_connection import db, KitchenOrder, Order
from datetime import datetime

kitchen_bp = Blueprint('kitchen', __name__)

@kitchen_bp.route('/kitchen')
@login_required
def index():
    # Get all active kitchen orders
    kitchen_orders = KitchenOrder.query.filter(KitchenOrder.status != 'Ready').all()
    return render_template('kitchen.html', kitchen_orders=kitchen_orders)

@kitchen_bp.route('/kitchen/update/<int:k_order_id>', methods=['POST'])
@login_required
def update_status(k_order_id):
    k_order = db.session.get(KitchenOrder, k_order_id)
    if k_order:
        new_status = request.form.get('status')
        k_order.status = new_status
        
        # Sync with main order status
        if new_status == 'Preparing':
            k_order.start_time = datetime.utcnow()
            k_order.order.order_status = 'Preparing'
        elif new_status == 'Ready':
            k_order.ready_time = datetime.utcnow()
            k_order.order.order_status = 'Ready'
            
        db.session.commit()
        flash('Kitchen order status updated.', 'success')
        
    return redirect(url_for('kitchen.index'))
