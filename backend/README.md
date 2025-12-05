# Nutriflow Backend - FastAPI

Production-ready FastAPI backend for health super-app with PostgreSQL, JWT auth, and mock AI extraction.

## 🔧 Setup Instructions

### Prerequisites
- Python 3.10 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)

### Step 1: Create Virtual Environment
```bash
cd backend
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Setup PostgreSQL Database

#### On Windows (using pgAdmin):
1. Install PostgreSQL from postgresql.org
2. Open pgAdmin (should auto-open)
3. Right-click on Databases → Create → Database
4. Name it: `nutriflow_db`
5. Create user:
   - Right-click Roles → Create → Role
   - Name: `nutriflow_user`
   - Set password: `nutriflow_pass`
   - Grant privileges

#### On macOS/Linux:
```bash
# Create database
createdb nutriflow_db

# Create user and grant privileges
psql -d nutriflow_db -c "CREATE USER nutriflow_user WITH PASSWORD 'nutriflow_pass';"
psql -d nutriflow_db -c "ALTER ROLE nutriflow_user SET client_encoding TO 'utf8';"
psql -d nutriflow_db -c "ALTER ROLE nutriflow_user SET default_transaction_isolation TO 'read committed';"
psql -d nutriflow_db -c "GRANT ALL PRIVILEGES ON DATABASE nutriflow_db TO nutriflow_user;"
```

### Step 4: Configure Environment Variables
Create/edit `.env`:
```env
DATABASE_URL=postgresql://nutriflow_user:nutriflow_pass@localhost:5432/nutriflow_db
SECRET_KEY=your-super-secret-key-min-32-chars-change-in-prod
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=True
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
CORS_ORIGINS=["http://localhost:3000","http://localhost:8081"]
```

### Step 5: Run Server
```bash
uvicorn app.main:app --reload --port 8000
```

✅ Server ready at: http://localhost:8000

## 📚 API Documentation

### Access Interactive Docs
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Testing Endpoints

#### 1. Register User
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePass123",
    "name": "John Doe",
    "age": 28,
    "goal": "weight_loss"
  }'
```

#### 2. Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePass123"
  }'
```
Response includes `access_token` - save for authenticated requests.

#### 3. Get Current User (Protected)
```bash
curl -X GET "http://localhost:8000/api/users/me" \
  -H "Authorization: Bearer {your_access_token}"
```

#### 4. Create Recipe
```bash
curl -X POST "http://localhost:8000/api/recipes" \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Healthy Buddha Bowl",
    "description": "Nutritious bowl with quinoa and veggies",
    "ingredients": [
      {"name": "Quinoa", "quantity": 1, "unit": "cup"},
      {"name": "Chickpeas", "quantity": 1, "unit": "can"}
    ],
    "steps": [
      "Cook quinoa according to package instructions",
      "Roast chickpeas with olive oil at 400°F for 20 minutes"
    ],
    "calories": 425,
    "macros": {"protein": 15, "carbs": 52, "fat": 18},
    "prep_time_minutes": 15,
    "cook_time_minutes": 25,
    "servings": 1
  }'
```

#### 5. Import Recipe from Video
```bash
curl -X POST "http://localhost:8000/api/recipes/import-video" \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{
    "video_url": "https://www.tiktok.com/@example/video/123456",
    "source_type": "tiktok"
  }'
```

#### 6. Create Meal Plan
```bash
curl -X POST "http://localhost:8000/api/planner" \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{
    "week_start_date": "2024-01-15T00:00:00",
    "meal_items": [
      {
        "recipe_id": 1,
        "day_of_week": 0,
        "meal_type": "breakfast",
        "servings": 1.0
      }
    ]
  }'
```

#### 7. Generate Grocery List
```bash
curl -X POST "http://localhost:8000/api/grocery/generate/1" \
  -H "Authorization: Bearer {token}"
```

#### 8. Log Workout
```bash
curl -X POST "http://localhost:8000/api/workouts" \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{
    "exercise_name": "Bench Press",
    "sets": 4,
    "reps": 8,
    "weight": 185.0,
    "weight_unit": "lbs",
    "notes": "Good form, felt strong",
    "duration_minutes": 30
  }'
```

## 🏗️ Project Architecture

### Layered Structure
```
Routes (API endpoints)
   ↓
Controllers (Request handling)
   ↓
Services (Business logic)
   ↓
Models (Database/ORM)
   ↓
Database (PostgreSQL)
```

### File Responsibilities

| File | Purpose |
|------|---------|
| `main.py` | FastAPI app setup, route registration |
| `config.py` | Environment config loader |
| `database/connection.py` | SQLAlchemy engine, session factory |
| `models/db_models.py` | SQLAlchemy ORM models |
| `schemas/*.py` | Pydantic validation schemas |
| `routes/*.py` | API endpoint handlers |
| `services/*.py` | Business logic implementation |
| `middleware/jwt_auth.py` | JWT token validation |
| `utils/auth.py` | Password hashing, token creation |

## 🔐 Security Features

### Password Security
- Bcrypt hashing (10 rounds)
- Never stored in plain text
- Verified on login

### JWT Authentication
- HS256 algorithm
- 30-minute expiration (configurable)
- Refresh endpoint for token rotation

### CORS Protection
- Whitelist specific origins
- Prevents unauthorized cross-origin requests

### SQL Injection Prevention
- SQLAlchemy ORM parameterized queries
- No string concatenation in SQL

## 🤖 AI Extraction (Mock)

The `services/ai_extraction.py` contains placeholder functions:

### Current Implementation
```python
def extract_video_recipe_from_url(video_url, source_type="tiktok"):
    # Returns mock recipe data
    return {
        "title": "Healthy Buddha Bowl",
        "ingredients": [...],
        "steps": [...],
        "calories": 425,
        "macros": {...}
    }
```

### To Implement Real AI:

1. **Add Video Download** (yt-dlp)
```python
import yt_dlp
def download_video(url):
    ydl_opts = {'format': 'best', 'quiet': True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return info['_filename']
```

2. **Add Speech-to-Text** (Whisper)
```python
import whisper
def transcribe_audio(video_path):
    model = whisper.load_model("base")
    result = model.transcribe(video_path)
    return result["text"]
```

3. **Add OCR** (EasyOCR)
```python
import easyocr
def extract_text_from_frames(video_path):
    reader = easyocr.Reader(['en'])
    # Extract frames and read text
    return extracted_text
```

4. **Add LLM** (OpenAI/Claude)
```python
import openai
def structure_recipe(transcript, ocr_text):
    prompt = f"Extract recipe from: {transcript}\n{ocr_text}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return parse_recipe_json(response.choices[0].message.content)
```

## 📊 Database Migrations

Currently, tables are created automatically on app startup:
```python
# app/main.py
Base.metadata.create_all(bind=engine)
```

For production, use Alembic:
```bash
# Initialize migrations
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Add new table"

# Apply migration
alembic upgrade head
```

## 🧪 Testing

### Create Test User
Visit http://localhost:8000/docs and try the register endpoint

### Example Test Flow
1. Register user
2. Get token from login
3. Create recipe with token
4. Create meal plan
5. Generate grocery list
6. Log workout

## 🚀 Deployment

### Production Checklist
- [ ] Change `SECRET_KEY` to secure 32-char string
- [ ] Set `DEBUG=False`
- [ ] Use strong database password
- [ ] Enable HTTPS/SSL
- [ ] Setup proper CORS origins
- [ ] Add rate limiting
- [ ] Setup logging and monitoring
- [ ] Use environment-specific configs

### Docker Deployment
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🐛 Troubleshooting

### Database Connection Error
```
Error: could not connect to server: Connection refused

Fix:
1. Start PostgreSQL service
2. Verify DATABASE_URL in .env
3. Check credentials
4. Test connection: psql postgresql://user:pass@localhost/db
```

### JWT Token Invalid
```
Error: Invalid or expired token

Fix:
1. Ensure token not expired (default 30 min)
2. Include full token in Authorization header
3. Use Bearer prefix: "Bearer {token}"
4. Re-login if needed
```

### CORS Error
```
Error: Access to XMLHttpRequest blocked by CORS policy

Fix:
1. Add frontend URL to CORS_ORIGINS in .env
2. Restart server after changing .env
3. Verify exact URL (http vs https, localhost vs 127.0.0.1)
```

### Module Not Found
```
Error: ModuleNotFoundError: No module named 'app'

Fix:
1. Ensure running from backend/ directory
2. Verify venv is activated
3. Run: pip install -r requirements.txt
4. Check Python path: echo $PYTHONPATH
```

## 📈 Performance Tips

- Use pagination for large lists (skip, limit)
- Add database indexes for frequently queried fields
- Cache frequently accessed data
- Use connection pooling (SQLAlchemy pool_size)
- Add query timeouts to prevent hangs

## 📚 Code Examples

### Adding New Endpoint
```python
# routes/recipes.py
@router.post("/my-new-endpoint", response_model=ResponseSchema)
async def my_endpoint(
    request: RequestSchema,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        result = MyService.do_something(db, current_user.user_id, request)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
```

### Adding Business Logic
```python
# services/my_service.py
class MyService:
    @staticmethod
    def do_something(db: Session, user_id: int, data: RequestSchema) -> ResponseSchema:
        # Verify ownership
        item = db.query(Item).filter(Item.id == data.id).first()
        if not item:
            raise ValueError("Item not found")
        if item.user_id != user_id:
            raise ValueError("Access denied")
        
        # Implement logic
        item.field = data.value
        db.add(item)
        db.commit()
        db.refresh(item)
        
        return item
```

## 📞 Support & Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [Pydantic Validation](https://docs.pydantic.dev/)
- [JWT Best Practices](https://tools.ietf.org/html/rfc8949)

---

**Ready to power your health app! 💪**
