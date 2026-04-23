# 🛒 Django E-commerce Project

A full-featured eCommerce web application built with **Django**, supporting authentication, shopping cart, checkout system, and product management.

---

## 🚀 Features

### 👤 User System

* Custom user model (email-based login)
* Registration & login system
* Session-based authentication
* Redirect after login (`next` handling)

### 🛍️ Product System

* Categories & products
* Product images (main + gallery)
* Search functionality (Q lookup)
* SEO-friendly URLs (slug system)

### 🛒 Cart System

* Session-based cart for guests
* User-based cart for authenticated users
* Add / remove / increase / decrease items
* Real-time cart counter (context processor)
* AJAX JSON responses

### 💳 Checkout System

* Order creation from cart
* Order items tracking
* Stock deduction after purchase
* Cart migration (session → user cart)
* Atomic transaction safety

### ⚙️ Backend Features

* Django ORM optimization (`select_related`, `prefetch_related`)
* Aggregations (`Sum`, `F expressions`)
* Unique constraints on cart items
* Context processors for global cart data

---

## 🧱 Project Structure

```
project_Ecommerce/
│
├── stor/              # Products & categories
├── cart/              # Cart logic
├── order/             # Checkout system
├── users_auth/        # Authentication system
├── core/              # Settings & config
└── manage.py
```

---

## 🗃️ Models Overview

### Product

* name, price, quantity, slug
* category relation
* images (main + gallery)

### Cart

* user OR session-based
* automatic total calculation

### CartItem

* product + quantity
* unique constraint per cart/product

### Order

* user info + shipping details
* total price + status tracking

### OrderItem

* snapshot of product price at purchase time

---

## 🔁 Main Flows

### 🛒 Add to Cart

* Create or retrieve cart
* Add product or increase quantity
* Return updated cart count (JSON)

### 💳 Checkout Flow

1. Validate authentication
2. Convert session cart → user cart
3. Create order
4. Create order items
5. Decrease product stock
6. Clear cart
7. Return success message

---

## ⚡ Performance Techniques Used

* `select_related()` → foreign key optimization
* `prefetch_related()` → reverse relations (images, cart items)
* `F()` expressions → safe stock updates
* Aggregations → cart totals
* Context processors → global cart counter

---

## 🔐 Authentication

Custom user model:

* Login via email
* Password validation
* Password confirmation on registration

---

## 📦 Requirements

```
Django
django-environ
Pillow
```

---

## 🛠️ Setup

```bash
git clone <repo-url>
cd project_Ecommerce

python -m venv venv
venv\Scripts\activate  # Windows

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

---

## ⚠️ Notes

* `.env` file must be configured correctly:

```
SECRET_KEY=your_key
DATABASE_URL=sqlite:///db.sqlite3
```

* Session cart automatically created for anonymous users

---

## 📌 Future Improvements

* Payment gateway integration
* Order tracking UI
* Redis caching for cart
* API (Django REST Framework)
* Admin dashboard improvements

---

## 👨‍💻 Author

Built with Django by a backend developer focused on scalable system design and real-world eCommerce architecture.
