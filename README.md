# Electro Mart – Online Electronics Shopping Website

Electro Mart is a Django-based e-commerce web application designed for buying and managing electronic products online. It provides customers with product browsing, shopping cart, customer profiles, and order management features.

## Features

- User registration and login
- Browse electronic products and categories
- Product details with images, descriptions, and pricing
- Live product stock availability
- Add products to shopping cart
- Quantity validation based on available stock
- Customer profile management
- Order placement and order management
- Django Jazzmin-based admin panel
- Product and stock management through Django Admin

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Database:** SQLite
- **Admin Panel:** Django Jazzmin
- **Version Control:** Git and GitHub

## Project Structure

```text
Electronic-Mart/
│
├── manage.py
├── mobile/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── mymobile/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   └── urls.py
│
├── requirements.txt
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/shaikhmuzaffar5123/Electronic-Mart.git
```

2. Navigate to the project directory:

```bash
cd Electronic-Mart
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Apply database migrations:

```bash
python manage.py migrate
```

6. Create an admin account:

```bash
python manage.py createsuperuser
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open the application:

```text
http://127.0.0.1:8000/
```

Admin panel:

```text
http://127.0.0.1:8000/admin/
```

## Security

- Secret keys and email credentials should be configured using environment variables.
- `.env`, database files, virtual environments, and uploaded media are excluded through `.gitignore`.
- Never commit passwords or private credentials to GitHub.

## Developer

**Muzaffar Shaikh**

- GitHub: https://github.com/shaikhmuzaffar5123
- LinkedIn: https://www.linkedin.com/in/shaikh-muzaffar/

## Project Repository

https://github.com/shaikhmuzaffar5123/Electronic-Mart
