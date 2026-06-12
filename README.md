# Tradexa Assignment — Django Multi-Database App

A Django project with two apps using two separate SQLite databases, custom user model, authentication, and an admin dashboard.

---

## Project Structure

```
tradexa_assignment/
├── users/                    # App 1 — User & Post models
│   ├── models.py             # User (AbstractUser) + Post (model-level FK)
│   ├── views.py              # register, login, logout, create_post, my_posts
│   ├── forms.py              # RegisterForm, LoginForm, PostForm
│   ├── admin.py              # UserAdmin, PostAdmin
│   └── urls.py
├── products/                 # App 2 — Product model
│   ├── models.py             # Product model
│   └── admin.py              # ProductAdmin
├── templates/
│   ├── base.html
│   └── users/
│       ├── register.html
│       ├── login.html
│       ├── create_post.html
│       └── my_posts.html
├── tradexa_assignment/
│   ├── settings.py           # Dual DB config + AUTH_USER_MODEL
│   ├── database_router.py    # Routes users→default, products→products_db
│   └── urls.py
├── users_db.sqlite3          # DB 1: User, Post, auth, sessions, admin
├── products_db.sqlite3       # DB 2: Product
└── manage.py
```

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd tradexa_assignment
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install django
```

### 4. Run migrations
```bash
# Migrate users_db (default)
python manage.py migrate --database=default

# Migrate products_db
python manage.py migrate --database=products_db
```

### 5. Create a superuser (for admin access)
```bash
python manage.py createsuperuser
```

### 6. Run the server
```bash
python manage.py runserver
```

---

## Database Configuration

| Database         | File                  | Models stored                          |
|------------------|-----------------------|----------------------------------------|
| `default`        | `users_db.sqlite3`    | User, Post, auth, sessions, admin logs |
| `products_db`    | `products_db.sqlite3` | Product                                |

The `DatabaseRouter` in `tradexa_assignment/database_router.py` automatically routes queries to the correct database.

---

## Key Design Decisions

### Model-level FK (not DB-level)
The `Post` model stores `user_id` as a plain `IntegerField` — no `ForeignKey` to `User`. This satisfies the requirement: *"Foreign key relationship on model level not on database level"*.

```python
class Post(models.Model):
    user_id = models.IntegerField()   # No DB constraint
    text = models.TextField()
    ...

    def get_user(self):
        return User.objects.get(pk=self.user_id)
```

---

## URLs

| URL              | Description                              | Auth required |
|------------------|------------------------------------------|---------------|
| `/register/`     | Register a new account                   | No            |
| `/login/`        | Login                                    | No            |
| `/logout/`       | Logout                                   | Yes           |
| `/create-post/`  | Create a new post (authenticated only)   | Yes           |
| `/my-posts/`     | View your posts                          | Yes           |
| `/admin/`        | Django admin dashboard                   | Staff/Super   |

---

## Default Admin Credentials

```
Username : admin
Password : Admin@1234
```

> **Change these before deploying to production!**

---

## Admin Dashboard

All models are registered:
- `User` — manage all users
- `Post` — view/edit all posts
- `Product` — manage products (routed to `products_db`)
