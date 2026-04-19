from flask import Flask, redirect, url_for
from config import Config
from database.db_connection import db, User
from flask_login import LoginManager
from flask_migrate import Migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    Migrate(app, db)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Register blueprints
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.menu import menu_bp
    from routes.tables import tables_bp
    from routes.orders import orders_bp
    from routes.kitchen import kitchen_bp
    from routes.billing import billing_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(menu_bp)
    app.register_blueprint(tables_bp)   
    app.register_blueprint(orders_bp)
    app.register_blueprint(kitchen_bp)
    app.register_blueprint(billing_bp)

    @app.route('/')
    def index():
        return redirect(url_for('auth.login'))

    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        # Create all tables if they don't exist
        db.create_all()
        # Add a default admin user if none exists
        if not User.query.filter_by(email='admin@restaurant.com').first():
            admin = User(name='Admin User', email='admin@restaurant.com', role='Admin')
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("Default admin user created: admin@restaurant.com / admin123")
    app.run(debug=True, port=5000)
