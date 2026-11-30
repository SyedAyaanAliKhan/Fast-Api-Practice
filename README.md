# 📝 Social Posts API

> A FastAPI backend for a social-style posting platform with user accounts, JWT authentication, posts, and voting. Built step by step: raw SQL → SQLAlchemy → Alembic migrations → Pydantic validation → JWT auth.

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red)
![Alembic](https://img.shields.io/badge/Alembic-migrations-orange)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-e92063)
![JWT](https://img.shields.io/badge/Auth-JWT-black?logo=jsonwebtokens)

---

## 📖 About

> 📺 **Note:** This is a learning project. I built it side by side while following a FastAPI tutorial on YouTube, experimenting with the code and extending it along the way.

This project began as a plain Python script running raw SQL (`SELECT * FROM ...`) against a database. Over time it grew into a complete REST API, with each stage adding a layer of structure and safety:

| Stage | What changed | Why it mattered |
|-------|--------------|-----------------|
| **1. Raw SQL** | Hand-written queries from Python | Learned how the database really works |
| **2. SQLAlchemy ORM** | Tables became Python models, queries became session calls | Safer, more readable, and less repetitive |
| **3. Alembic** | Versioned schema migrations replaced `create_all()` | Schema changes without losing data |
| **4. Pydantic** | Request/response schemas and settings validation | Clean API contracts, kept separate from DB models |
| **5. JWT + bcrypt** | Token-based authentication and password hashing | Secure, stateless, protected routes |

## ✨ Features

- 👤 **User registration and login** with bcrypt-hashed passwords
- 🔐 **JWT authentication** via OAuth2 password flow (Bearer tokens with expiry)
- 📰 **Posts**: create, read, update, and delete, each owned by a user
- 👍 **Voting system**: users can vote on posts (composite primary key prevents duplicate votes)
- 🔢 **Vote counts** returned alongside posts (`PostOut`)
- 🔄 **Alembic migrations** for version-controlled schema changes
- ✅ **Pydantic v2 schemas** for validation and serialization
- ⚙️ **Typed settings** loaded from environment variables with `pydantic-settings`
- 🌐 **CORS middleware** enabled
- 📚 **Auto-generated interactive docs** (Swagger UI and ReDoc)

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Validation | Pydantic v2 / pydantic-settings |
| Auth | python-jose (JWT), passlib (bcrypt) |
| Server | Uvicorn |

## 📂 Project Structure

```
.
├── alembic/                  # Migration environment and versions
│   └── versions/
├── app/
│   ├── main.py               # App entry point, CORS, router registration
│   ├── config.py             # Settings loaded from .env
│   ├── database.py           # Engine, SessionLocal, Base, get_db dependency
│   ├── models.py             # SQLAlchemy models: User, Post, Votes
│   ├── schemas.py            # Pydantic schemas
│   ├── oauth2.py             # JWT creation/verification, get_user dependency
│   ├── utils.py              # Password hashing helpers
│   └── routers/
│       ├── auth.py           # Login
│       ├── user.py           # User registration and lookup
│       ├── post.py           # Post CRUD
│       └── votes.py          # Voting
├── alembic.ini
├── requirements.txt
├── .env                      # Local environment variables (not committed)
└── README.md
```

## 🗄️ Database Schema

```
users                     posts                         votes
─────                     ─────                         ─────
id (PK)                   id (PK)                       user_id (PK, FK → users.id)
email (unique)            title                         post_id (PK, FK → posts.id)
password (hashed)         content
created_at                published (default true)
                          created_at
                          owner_id (FK → users.id)
```

Deleting a user cascades to their posts and votes, and deleting a post cascades to its votes.

## ⚙️ Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL running locally or remotely

### 1. Clone the repository

```bash
git clone https://github.com/SyedAyaanAliKhan/Fast-Api-Practice.git
cd Fast-Api-Practice
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database

```sql
CREATE DATABASE your_database_name;
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_HOSTNAME=localhost
DATABASE_PORT=5432
DATABASE_PASSWORD=your_db_password
DATABASE_NAME=your_database_name
DATABASE_USERNAME=postgres
SECRET_KEY=your_long_random_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Generate a strong secret key with:

```bash
openssl rand -hex 32
```

> ⚠️ Never commit your `.env` file. Add it to `.gitignore`.

### 6. Run migrations

```bash
alembic upgrade head
```

### 7. Start the server

```bash
uvicorn app.main:app --reload
```

The API is now running at **http://127.0.0.1:8000**

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 🔄 Working with Alembic

```bash
# Generate a migration after changing models.py
alembic revision --autogenerate -m "describe your change"

# Apply all pending migrations
alembic upgrade head

# Roll back the last migration
alembic downgrade -1

# View migration history
alembic history
```

> Table creation is handled by Alembic, so `Base.metadata.create_all()` is intentionally commented out in `main.py`.

## 🔐 Authentication Flow

1. **Register**: `POST /users` with an email and password. The password is hashed with bcrypt before it is stored.
2. **Login**: `POST /login` with form data (`username` = email, `password`). The API returns a JWT access token.
3. **Authorize**: send the token on protected requests:

   ```
   Authorization: Bearer <access_token>
   ```

4. **Verify**: `oauth2.get_user` decodes the token, reads the `user_id` claim, and loads the user from the database. Invalid or expired tokens return `401 Unauthorized`.

Tokens are signed with the algorithm and secret from your `.env` and expire after `ACCESS_TOKEN_EXPIRE_MINUTES`.

## 📡 API Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|:----:|
| `GET` | `/` | Health check / hello world | ❌ |
| `POST` | `/users` | Register a new user | ❌ |
| `GET` | `/users/{id}` | Get a user by ID | ❌ |
| `POST` | `/login` | Log in and receive a JWT | ❌ |
| `GET` | `/posts` | List posts with vote counts | ✅ |
| `GET` | `/posts/{id}` | Get a single post | ✅ |
| `POST` | `/posts` | Create a post | ✅ |
| `PUT` | `/posts/{id}` | Update your post | ✅ |
| `DELETE` | `/posts/{id}` | Delete your post | ✅ |
| `POST` | `/vote` | Add (`dir: 1`) or remove (`dir: 0`) a vote | ✅ |

## 🧪 Example Requests

**Register a user**

```bash
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "strongpassword"}'
```

**Log in**

```bash
curl -X POST http://127.0.0.1:8000/login \
  -d "username=user@example.com&password=strongpassword"
```

Response:

```json
{
  "access_token": "eyJhbGciOi...",
  "token_type": "bearer"
}
```

**Create a post**

```bash
curl -X POST http://127.0.0.1:8000/posts \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "My first post", "content": "Hello world!", "published": true}'
```

**Vote on a post**

```bash
curl -X POST http://127.0.0.1:8000/vote \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"post_id": 1, "dir": 1}'
```

## 🧠 Design Notes

- **Models vs. schemas:** SQLAlchemy models (`models.py`) describe the database, while Pydantic schemas (`schemas.py`) describe what the API accepts and returns. Password hashes never leave the API because responses use `UserOut`.
- **Dependency injection:** `get_db` provides a session per request and always closes it; `get_user` protects routes by resolving the current user from the token.
- **Typed configuration:** `pydantic-settings` validates environment variables at startup, so a missing or malformed value fails fast instead of at runtime.
- **Composite primary key on votes:** `(user_id, post_id)` guarantees a user can only vote once per post at the database level.

## 🗺️ Roadmap

- [ ] Restrict CORS to specific origins for production
- [ ] Refresh tokens
- [ ] Pagination and search on posts
- [ ] Automated tests with pytest
- [ ] Docker and docker-compose setup
- [ ] CI/CD pipeline and deployment

## 🤝 Contributing

Issues and pull requests are welcome. Feel free to open an issue to discuss a change.

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.

## 👤 Author

**Syed Ayaan Ali Khan**
GitHub: [@SyedAyaanAliKhan](https://github.com/SyedAyaanAliKhan)

---

⭐ If this project helped you, consider giving it a star!
