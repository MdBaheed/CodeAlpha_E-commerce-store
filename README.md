# Gadget Grove — Full-Stack E-Commerce Website (CodeAlpha Task 1)

A beginner-friendly, full-stack e-commerce web application (**Gadget Grove**) built for the **CodeAlpha Internship (Task 1)** using **Django**, **Django Templates**, **HTML/CSS/JavaScript**, and **SQLite**.

It demonstrates a clean, secure student portfolio storefront featuring a responsive product catalog, product detail pages, session-based shopping cart, server-validated **demo checkout** (no real payment processing), user registration/login/logout, personal order history, and a customized Django Admin dashboard.

---

## Key Features

1. **Expanded Responsive Home Catalog**: Browse groceries, tech gadgets, home appliances, PS5 games, gym gadgets, and existing electronics with department sections, search, category filters, stock badges, and quick add-to-cart actions.
2. **Product Detail Page**: Displays product artwork, name, category, description, price, live stock status, and a quantity stepper.
3. **Session Shopping Cart**: Add items, update quantities, remove items, see live server-calculated subtotals/totals, and view helpful empty states.
4. **Demo Checkout Flow**: Clearly labeled simulated order checkout (`is_demo_order=True`) with minimal shipping fields and atomic database stock updates—no payment gateways or sensitive financial data.
5. **Authentication & Security**: User registration, login, and POST-only logout using Django's built-in `User` model and password hashing (never plain-text passwords).
6. **Account & Order History**: Signed-in users can view only their own placed orders, itemized line items, and totals.
7. **Django Admin Setup**: Administrators can create/edit products, adjust stock, inspect demo orders, and view order items inline.

---

## Tech Stack

- **Backend**: Python 3.15+, Django 6.1.4
- **Frontend**: Django Templates, HTML5, CSS3 (responsive grid & Flexbox), Vanilla JavaScript
- **Database**: SQLite (`db.sqlite3` via Django's default configuration)
- **Authentication**: Django `django.contrib.auth` with PBKDF2 password hashing and CSRF middleware

---

## Project Structure

```text
CodeAlpha_E-commerce-store/
├── ecommerce_site/
│   ├── settings.py          # Project settings, SQLite DB, templates, static/media config
│   └── urls.py              # Root URL routing (admin + store)
├── store/
│   ├── management/commands/
│   │   └── seed_products.py # Management command to seed 6 sample demo products
│   ├── migrations/
│   │   └── 0001_initial.py  # Database schema for Product, Order, OrderItem
│   ├── admin.py             # Customized Django Admin for products and orders
│   ├── cart.py              # Server-side session cart helpers & total calculation
│   ├── context_processors.py# Global cart badge count for all templates
│   ├── forms.py             # Server-validated forms (Register, Login, Cart, Checkout)
│   ├── models.py            # Product, Order, and OrderItem models
│   ├── tests.py             # Automated unit & integration tests
│   ├── urls.py              # Store app URL patterns
│   └── views.py             # Catalog, detail, cart, atomic checkout, auth, orders
├── static/store/
│   ├── css/styles.css       # Responsive storefront styling
│   ├── js/main.js           # Mobile nav toggle, dismissible alerts, qty stepper
│   └── images/*.svg         # Local SVG placeholder & sample product illustrations
├── templates/
│   ├── base.html            # Shared layout, navbar, demo strip, flash messages
│   └── store/               # Home, detail, cart, checkout, confirmation, orders, auth
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

---

## How to Make This Project (Step-by-Step Build Guide)

If you want to understand or rebuild this project from scratch for your portfolio, follow these stages:

1. **Set Up Python & Virtual Environment**
   - Create an isolated virtual environment (`.venv`) and install Django (`pip install django`).
   - Run `django-admin startproject ecommerce_site .` and `python manage.py startapp store`.
2. **Configure Settings & URLs**
   - Register `'store'` in `INSTALLED_APPS`.
   - Point `TEMPLATES['DIRS']` to `BASE_DIR / 'templates'` and `STATICFILES_DIRS` to `BASE_DIR / 'static'`.
   - Configure `LOGIN_URL`, `LOGIN_REDIRECT_URL`, and `LOGOUT_REDIRECT_URL`.
3. **Design Database Models (`store/models.py`)**
   - `Product`: name, auto-generated unique slug, category, description, `DecimalField` price, `PositiveIntegerField` stock, `is_active`, and local/uploaded image support.
   - `Order`: foreign key to Django's `User`, minimal demo delivery fields, status, server-computed `total_amount`, `is_demo_order=True`, and timestamp.
   - `OrderItem`: foreign key to `Order` and `Product`, snapshotting `product_name` and `unit_price` at purchase time so later price edits do not alter past receipts.
   - Generate and apply migrations with `makemigrations` and `migrate`.
4. **Build Cart & Server-Side Validation (`store/cart.py`, `store/forms.py`, `store/views.py`)**
   - Store only `{product_id: quantity}` in `request.session['cart']`.
   - Always calculate item prices and totals directly from the database (`Product.price`).
   - Use `CheckoutForm` + `transaction.atomic()` + `select_for_update()` during checkout to verify stock, create `Order` and `OrderItem` records, and decrement `Product.stock` safely.
5. **Add Authentication & Access Control**
   - Use Django's `UserCreationForm`, `LoginView`, and POST-only `LogoutView`.
   - Protect `checkout`, `order_confirmation`, and `order_history` with `@login_required`, filtering orders strictly by `user=request.user`.
6. **Create Templates, CSS, JS & Local Assets**
   - Build a clean `base.html` with CSRF tokens on every POST form, responsive CSS grid cards, mobile navigation toggle, quantity steppers, and local SVG product images in `static/store/images/`.
7. **Configure Django Admin & Seed Sample Data**
   - Register `Product` and `Order` (with `OrderItemInline`) in `store/admin.py`.
   - Write a custom management command (`seed_products.py`) to populate clearly labeled demo items.

---

## How This Project Clears the Disadvantages of Normal Websites

Basic or poorly built websites (such as static HTML/JS carts or naive tutorials) often suffer from major security, reliability, and usability flaws. Here is how this Django project solves them:

| Disadvantage in Normal / Naive Websites | How This Project Solves It |
|---|---|
| **Client-side price manipulation**: Normal front-end-only carts send product prices from the browser (`localStorage` or hidden `<input>` fields), allowing attackers to edit prices via DevTools. | **Server-side source of truth**: The session cart stores *only* `product_id` and `quantity`. Every price lookup, subtotal, and order total is computed strictly from `Product.price` in SQLite on the server. |
| **Overselling & negative stock**: Normal websites often skip stock checks or update stock non-atomically, letting multiple users buy the last item at the same time. | **Atomic transactions & stock checks**: `add_to_cart`, `update_cart_item`, and `checkout` validate quantities against live stock; checkout wraps stock verification and deduction inside `transaction.atomic()` with `select_for_update()`. |
| **Plain-text password leaks**: Beginner sites sometimes store raw passwords in a table or write weak custom hashing. | **Django built-in auth**: Passwords are validated with Django's password validators and salted/hashed automatically with PBKDF2 via `django.contrib.auth`. |
| **CSRF & logout vulnerabilities**: Naive forms omit CSRF tokens or allow GET-based logouts via `<a>` links. | **CSRF protection everywhere**: Django's `CsrfViewMiddleware` is active, every POST form includes `{% csrf_token %}`, and logout requires an authenticated POST form. |
| **Unauthorized order viewing (IDOR)**: Weak backends fetch `/orders/5/` without checking who owns order `#5`. | **Strict ownership enforcement**: `@login_required` and `get_object_or_404(Order, pk=order_id, user=request.user)` ensure users can only view their own orders. |
| **Broken external image links & paid API lock-in**: Tutorials often hotlink external URLs that expire or break offline. | **Self-contained local SVG assets**: Sample products use lightweight local SVG files in `static/store/images/` with an automatic fallback placeholder image. |
| **Poor empty states & unresponsive layouts**: Basic sites break on mobile screens or show blank pages when a cart or order list is empty. | **Responsive UI & clear states**: Mobile-first CSS grid/flexbox, hamburger nav, inline form error messages, dismissible alerts, and dedicated empty-state cards. |
| **No backend inventory management**: Static sites require editing HTML files manually to add or update items. | **Built-in Django Admin**: Store owners can add products, toggle availability, update prices/stock, and review orders directly from `/admin/`. |

---

## Quick Start (Windows 1-Click Launcher)

Double-click **`start_store.bat`** (or run `.\start_store.bat` in PowerShell) to automatically check migrations, start Django on `http://127.0.0.1:8000/`, and open the storefront in your browser.

---

## Setup & Installation (Manual Terminal Steps)

### 1. Create and Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(If `python` points to a Windows Store alias on your PC, use your installed Python binary such as `py -m venv .venv` or `python3.15 -m venv .venv`.)*

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Database Migrations

```bash
python manage.py migrate
```

### 4. Seed Sample Demo Products

Populate the catalog with 6 clearly labeled sample products (including in-stock, low-stock, and out-of-stock examples):

```bash
python manage.py seed_products
```

### 5. Create an Admin Account (Superuser)

```bash
python manage.py createsuperuser
```
Follow the prompts to choose an admin username, optional email, and password.

### 6. Start the Development Server

```bash
python manage.py runserver
```

Open your browser to:
- **Storefront**: http://127.0.0.1:8000/
- **Django Admin**: http://127.0.0.1:8000/admin/

---

## Adding Products Through Django Admin

1. Navigate to `http://127.0.0.1:8000/admin/` and sign in with your superuser account.
2. Click **Products** -> **Add product**.
3. Enter a **Name**, **Category**, **Description**, **Price**, and **Stock** count (keep **Is active** checked).
4. Optionally upload an image file (`.png`, `.jpg`, `.jpeg`, `.webp`, `.svg`) or leave it blank to display the built-in placeholder image.
5. Click **Save**—the product appears immediately on the storefront.

---

## Testing the Main Features

### Automated Tests

Run the built-in Django test suite covering catalog rendering, stock limits, server-side price integrity, login protection, atomic demo checkout, and order ownership isolation:

```bash
python manage.py test
```

### Manual Feature Checklist

1. **Browse & Filter**: Visit `/` and test searching (`keyboard`), filtering by category (`Workspace`), and checking **In stock only**.
2. **Product Detail & Stock Guard**: Open *Adjustable Aluminum Laptop Stand* (0 stock) and verify adding to cart is blocked. Open *Minimalist Smart Watch* (5 stock) and try entering a quantity above 5—verify the server rejects it.
3. **Cart Management**: Add items to the cart, visit `/cart/`, update quantities, remove an item, and confirm totals update accurately.
4. **Registration & Auth**: Register a new account at `/account/register/`, log out using the navbar **Logout** button, and log back in at `/account/login/`.
5. **Demo Checkout**: Visit `/checkout/` while signed in, submit demo delivery info, and verify you land on the **Demo Order Confirmed** page and that product stock decreases in the catalog.
6. **Order History & Admin**: Check `/orders/` to see your order breakdown, then log in to `/admin/` to review the order and its line items.
