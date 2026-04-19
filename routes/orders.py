from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from database.db_connection import db, Order, OrderItem, Table, MenuItem, Category, KitchenOrder

orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/orders')
@login_required
def index():
    # Show active orders (Pending, Preparing, Ready, Served)
    active_orders = Order.query.filter(Order.order_status != 'Completed').order_by(Order.created_at.desc()).all()
    return render_template('orders.html', orders=active_orders)

@orders_bp.route('/orders/new')
@login_required
def new_order():
    # Fetch available tables and menu items
    tables = Table.query.filter(Table.status != 'Occupied').all()
    categories = Category.query.all()
    menu_items = MenuItem.query.filter_by(availability=True).all()
    
    # Organize menu items by category for easy selection in frontend
    menu_by_category = {}
    for cat in categories:
        menu_by_category[cat.category_name] = [item for item in menu_items if item.category_id == cat.category_id]
        
    return render_template('new_order.html', tables=tables, menu_by_category=menu_by_category)

@orders_bp.route('/api/orders/create', methods=['POST'])
@login_required
def create_order():
    data = request.json
    table_id = data.get('table_id')
    cart = data.get('cart', []) # list of dicts: {'item_id': int, 'quantity': int, 'price': float}
    
    if not table_id or not cart:
        return jsonify({'status': 'error', 'message': 'Invalid data'}), 400
        
    table = db.session.get(Table, int(table_id))
    if not table:
        return jsonify({'status': 'error', 'message': 'Table not found'}), 404

    total_amount = sum(item['price'] * item['quantity'] for item in cart)

    # Create Order
    new_order = Order(
        table_id=table.table_id,
        waiter_id=current_user.user_id,
        order_type='Dine-in',
        order_status='Pending',
        total_amount=total_amount
    )
    db.session.add(new_order)
    db.session.flush() # Get order_id

    # Create Order Items
    for item in cart:
        order_item = OrderItem(
            order_id=new_order.order_id,
            item_id=item['item_id'],
            quantity=item['quantity'],
            price=item['price'],
            subtotal=item['price'] * item['quantity']
        )
        db.session.add(order_item)

    # Create Kitchen Order
    kitchen_order = KitchenOrder(
        order_id=new_order.order_id,
        status='Pending'
    )
    db.session.add(kitchen_order)

    # Update Table Status
    table.status = 'Occupied'

    db.session.commit()
    return jsonify({'status': 'success', 'order_id': new_order.order_id})
