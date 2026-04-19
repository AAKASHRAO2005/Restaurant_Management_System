from flask import Blueprint, render_template
from flask_login import login_required
from database.db_connection import db, Table, Order, Payment
from datetime import datetime

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
@login_required
def index():
    # Gather stats for the dashboard
    total_tables = Table.query.count()
    active_tables = Table.query.filter(Table.status != 'Available').count()
    total_orders = Order.query.count()
    
    # Calculate today's sales
    today = datetime.utcnow().date()
    # sum of final_amount in Payment where the related order was created today
    todays_sales = db.session.query(db.func.sum(Payment.final_amount)).join(Order).filter(db.func.date(Order.created_at) == today).scalar() or 0.0
    
    return render_template('dashboard.html', 
                           total_tables=total_tables, 
                           active_tables=active_tables,
                           total_orders=total_orders,
                           todays_sales=todays_sales)
