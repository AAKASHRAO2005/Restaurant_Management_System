# SmartServe Restaurant Management System (RMS) 🍽️

A comprehensive, full-stack Restaurant Management System built with Python, Flask, SQLite, and Vanilla HTML/CSS/JS. It features a modern, premium "glassmorphic" user interface.

## 🌟 Features

- **Dashboard**: Real-time overview of active tables, today's sales, and total orders.
- **Menu Management**: Categorize and manage menu items and prices.
- **Table Management**: Add tables and dynamically track their status (Available, Occupied, Reserved, Cleaning).
- **Order System & POS**: Add items to a shopping cart, select tables, and push tickets to the kitchen.
- **Kitchen Display System (KDS)**: Kanban-style board for chefs to start preparing tickets and mark them as ready.
- **Billing & Payments**: Auto-generates itemized invoices with tax, processes payments (Cash/Card/UPI), and auto-resets tables.
- **Authentication**: Secure login system with hashed passwords and role-based access.

## 🛠️ Technology Stack

- **Backend**: Python 3, Flask, SQLAlchemy (ORM), Flask-Login
- **Database**: SQLite (Easy to migrate to MySQL/PostgreSQL via SQLAlchemy)
- **Frontend**: HTML5, CSS3 (Custom Glassmorphism Design System), Vanilla JS, FontAwesome (Icons)

## 🚀 Installation & Setup

1. **Clone the repository** (if using Git) or download the source code.

2. **Navigate to the project directory**:
   ```bash
   cd Restaurant
   ```

3. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   ```

4. **Activate the Virtual Environment**:
   - On **Windows**:
     ```powershell
     .\venv\Scripts\activate
     ```
   - On **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

5. **Install the Requirements**:
   ```bash
   pip install -r requirements.txt
   ```

6. **Run the Application**:
   ```bash
   python app.py
   ```
   *Note: On the first run, the SQLite database `restaurant.db` will be created automatically, and a default Admin user will be generated.*

7. **Access the Application**:
   Open your browser and navigate to: `http://127.0.0.1:5000`

## 🔐 Default Credentials

- **Email**: `admin@restaurant.com`
- **Password**: `admin123`

## 📂 Project Structure

```
restaurant/
├── app.py                  # Main Flask application and setup
├── config.py               # Environment configuration
├── requirements.txt        # Python dependencies
├── run.ps1                 # Helper script for Windows environments
├── database/
│   ├── db_connection.py    # SQLAlchemy models and schema definitions
│   └── restaurant.db       # Auto-generated SQLite database
├── routes/                 # Flask Blueprints
│   ├── auth.py             # Login/Logout logic
│   ├── billing.py          # Invoice generation & payments
│   ├── dashboard.py        # Analytics and overview
│   ├── kitchen.py          # Kitchen Display System
│   ├── menu.py             # Menu item management
│   ├── orders.py           # Order creation & cart logic
│   └── tables.py           # Table tracking
├── static/
│   └── css/
│       └── style.css       # Premium Glassmorphic UI design system
└── templates/              # Jinja2 HTML templates
    ├── base.html           # Main layout and sidebar navigation
    ├── login.html
    ├── dashboard.html
    ├── menu.html
    ├── tables.html
    ├── new_order.html
    ├── orders.html
    ├── kitchen.html
    └── billing.html
```

## 📈 Development Phases

- [x] **Phase 1**: Authentication, Dashboard, Menu Management, Table Management.
- [x] **Phase 2**: Point of Sale (POS) Order System, Kitchen Display System (KDS), Billing Module.
- [ ] **Phase 3**: Inventory Tracking & Customer Reservations (Upcoming).
- [ ] **Phase 4**: Advanced Analytics & Reports (Upcoming).

---
*Developed with modern UI/UX principles to provide a seamless restaurant management experience.*
