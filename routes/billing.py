from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from database.db_connection import db, Order, Payment, Table

billing_bp = Blueprint('billing', __name__)

@billing_bp.route('/billing')
@login_required
def index():
    # Get orders that are Ready or Served but not yet Completed
    pending_bills = Order.query.filter(Order.order_status.in_(['Ready', 'Served', 'Pending', 'Preparing'])).all()
    return render_template('billing.html', pending_bills=pending_bills)

@billing_bp.route('/billing/pay/<int:order_id>', methods=['POST'])
@login_required
def pay(order_id):
    order = db.session.get(Order, order_id)
    if not order:
        flash('Order not found.', 'error')
        return redirect(url_for('billing.index'))
        
    payment_method = request.form.get('payment_method')
    discount = float(request.form.get('discount', 0.0))
    
    # Simple tax calculation (e.g., 5% GST)
    tax = order.total_amount * 0.05
    final_amount = (order.total_amount + tax) - discount

    # Create Payment
    payment = Payment(
        order_id=order.order_id,
        payment_method=payment_method,
        amount=order.total_amount,
        tax=tax,
        discount=discount,
        final_amount=final_amount,
        payment_status='Completed'
    )
    db.session.add(payment)

    # Update Order
    order.order_status = 'Completed'

    # Free the Table
    if order.table_id:
        table = db.session.get(Table, order.table_id)
        if table:
            table.status = 'Available'

    db.session.commit()
    flash(f'Payment of ${final_amount:.2f} processed successfully! Table is now Available.', 'success')
    return redirect(url_for('billing.index'))
