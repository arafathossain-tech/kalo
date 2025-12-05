# Nutriflow - Health Super-App MVP

Complete full-stack health and nutrition tracking application with TikTok/Instagram recipe import, meal planning, grocery list generation, and workout logging.

## 📋 Project Structure

```
nutriflow/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py                 # Environment config
│   │   ├── main.py                   # FastAPI app entry
│   │   ├── database/
│   │   │   ├── connection.py         # SQLAlchemy setup
│   │   │   └── __init__.py
│   │   ├── models/
│   │   │   ├── db_models.py          # SQLAlchemy ORM models
│   │   │   └── __init__.py
│   │   ├── schemas/
│   │   │   └── __init__.py           # Pydantic schemas (request/response)
│   │   ├── routes/
│   │   │   ├── auth.py               # Authentication endpoints
│   │   │   ├── users.py              # User profile endpoints
│   │   │   ├── recipes.py            # Recipe CRUD + video import
│   │   │   ├── planner.py            # Meal planning endpoints
│   │   │   ├── grocery.py            # Grocery list endpoints
│   │   │   ├── workouts.py           # Workout logging endpoints
│   │   │   └── __init__.py
│   │   ├── services/
│   │   │   ├── ai_extraction.py      # Mock AI for video extraction
│   │   │   ├── user_service.py       # User business logic
│   │   │   ├── recipe_service.py     # Recipe business logic
│   │   │   ├── meal_plan_service.py  # Meal planning logic
│   │   │   ├── grocery_service.py    # Grocery list generation
│   │   │   ├── workout_service.py    # Workout logging logic
│   │   │   └── __init__.py
│   │   ├── middleware/
│   │   │   ├── jwt_auth.py           # JWT authentication
│   │   │   └── __init__.py
│   │   └── utils/
│   │       ├── auth.py               # Password hashing, JWT tokens
│   │       └── __init__.py
│   ├── .env                          # Environment variables
│   ├── requirements.txt              # Python dependencies
│   └── README.md                     # Backend setup guide
│
└── frontend/
    ├── lib/
    │   ├── main.dart                 # App entry point
    │   ├── models/
    │   │   └── models.dart           # Dart models (User, Recipe, etc.)
    │   ├── services/
    │   │   └── api_service.dart      # HTTP client for backend API
    │   ├── providers/
    │   │   └── auth_provider.dart    # Riverpod state management
    │   ├── screens/
    │   │   ├── home_screen.dart      # Main navigation
    │   │   ├── auth/
    │   │   │   ├── login_screen.dart
    │   │   │   └── register_screen.dart
    │   │   ├── recipes/
    │   │   │   └── recipes_screen.dart
    │   │   ├── planner/
    │   │   │   └── planner_screen.dart
    │   │   ├── grocery/
    │   │   │   └── grocery_screen.dart
    │   │   ├── workouts/
    │   │   │   └── workouts_screen.dart
    │   │   └── profile/
    │   │       └── profile_screen.dart
    │   ├── widgets/                  # Reusable widgets
    │   ├── utils/                    # Utility functions
    │   └── constants/                # App constants
    ├── pubspec.yaml                  # Flutter dependencies
    └── README.md                     # Frontend setup guide
```

## 🚀 Quick Start

### Backend Setup

1. **Install Python 3.10+**
```bash
python --version
```

2. **Navigate to backend**
```bash
cd backend
```

3. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Setup PostgreSQL**
```bash
# Install PostgreSQL, then create database:
createdb nutriflow_db
# Create user (optional):
createuser nutriflow_user -P  # Password: nutriflow_pass
```

6. **Configure .env**
Edit `backend/.env` with your actual values:
```
DATABASE_URL=postgresql://nutriflow_user:nutriflow_pass@localhost:5432/nutriflow_db
SECRET_KEY=your-secure-key-here-min-32-chars
```

7. **Run migrations** (tables created automatically)
```bash
python -m app.main
```

8. **Start server**
```bash
uvicorn app.main:app --reload --port 8000
```

Server runs at: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Frontend Setup

1. **Install Flutter 3.13+**
```bash
flutter --version
flutter doctor
```

2. **Navigate to frontend**
```bash
cd frontend
```

3. **Get dependencies**
```bash
flutter pub get
```

4. **Update API URL** (if backend not localhost)
Edit `lib/services/api_service.dart`:
```dart
final String baseUrl = 'http://your-backend-url:8000/api';
```

5. **Run on emulator or device**
```bash
flutter run
```

## 📱 MVP Features

### 1. User Accounts ✅
- Email/password registration
- JWT-based authentication
- Secure password hashing (bcrypt)
- User profile (name, age, avatar, fitness goal)

### 2. Recipe Management ✅
- **Manual Recipe Entry**: Title, ingredients, steps, calories, macros
- **Video Import**: TikTok/Instagram links (mock AI extraction)
- **File Upload**: Upload video directly (placeholder)
- Mock AI extraction structure ready for:
  - Whisper (speech-to-text)
  - OCR (text from video frames)
  - LLM (structured data extraction)

### 3. Meal Planner ✅
- Create weekly meal plans
- Drag recipes to days/meal types
- View complete week at a glance
- Manage meals: breakfast, lunch, dinner, snacks

### 4. Grocery List ✅
- Auto-generate from meal plan
- Aggregate ingredients by name
- Combine quantities intelligently
- Check off items while shopping
- Save multiple lists

### 5. Workout Logger ✅
- Log exercises: name, sets, reps, weight
- Track duration and notes
- View workout history (most recent first)
- Delete entries

### 6. User Profile ✅
- View profile info
- Update profile
- Change fitness goal
- Logout functionality

## 🔑 API Endpoints

### Authentication
```
POST   /api/auth/register        # Register new user
POST   /api/auth/login           # Login
POST   /api/auth/refresh         # Refresh token
```

### Recipes
```
GET    /api/recipes              # List user recipes
GET    /api/recipes/{id}         # Get recipe details
POST   /api/recipes              # Create manual recipe
POST   /api/recipes/import-video # Import from video URL
POST   /api/recipes/upload-video # Upload video file
PUT    /api/recipes/{id}         # Update recipe
DELETE /api/recipes/{id}         # Delete recipe
```

### Meal Planner
```
GET    /api/planner              # List meal plans
GET    /api/planner/{id}         # Get meal plan
POST   /api/planner              # Create meal plan
POST   /api/planner/{id}/meals   # Add meal
DELETE /api/planner/{id}/meals/{meal_id}  # Remove meal
PUT    /api/planner/{id}/update  # Update plan
DELETE /api/planner/{id}         # Delete plan
```

### Grocery
```
GET    /api/grocery              # List grocery lists
GET    /api/grocery/{id}         # Get list
POST   /api/grocery/generate/{plan_id}  # Generate from meal plan
PUT    /api/grocery/{id}         # Update list
PUT    /api/grocery/{id}/items/{item_id}/check  # Check item
DELETE /api/grocery/{id}         # Delete list
```

### Workouts
```
GET    /api/workouts             # Get workout history
GET    /api/workouts/{id}        # Get workout
POST   /api/workouts             # Log workout
DELETE /api/workouts/{id}        # Delete workout
```

### User
```
GET    /api/users/me             # Get profile
GET    /api/users/{id}           # Get other user
PUT    /api/users/me             # Update profile
DELETE /api/users/me             # Delete account
```

## 🔐 Authentication

All protected endpoints require JWT token in Authorization header:
```
Authorization: Bearer <your_access_token>
```

## 📊 Database Schema

### Users
```sql
- id (PK)
- email (UNIQUE)
- password_hash
- name
- avatar_url
- age
- goal (weight_loss|muscle_gain|maintenance)
- created_at, updated_at
```

### Recipes
```sql
- id (PK)
- user_id (FK)
- title
- ingredients (JSON)
- steps (JSON)
- calories, macros (JSON)
- source_url, source_type (tiktok|instagram|manual)
- prep_time_minutes, cook_time_minutes
- created_at, updated_at
```

### MealPlans & MealItems
```sql
meal_plans:
- id (PK)
- user_id (FK)
- week_start_date
- created_at, updated_at

meal_items:
- id (PK)
- meal_plan_id (FK)
- recipe_id (FK)
- day_of_week (0-6)
- meal_type (breakfast|lunch|dinner|snack)
- servings
```

### GroceryLists & Items
```sql
grocery_lists:
- id (PK)
- user_id (FK)
- meal_plan_id (FK, optional)
- items (JSON)
- is_completed
- created_at, updated_at

grocery_items:
- id (PK)
- grocery_list_id (FK)
- recipe_id (FK, optional)
- name
- quantity, unit
- is_checked
```

### Workouts
```sql
- id (PK)
- user_id (FK)
- exercise_name
- sets, reps
- weight, weight_unit
- notes, duration_minutes
- created_at
```

## 🤖 AI Integration Roadmap

### Current (Mock)
- Placeholder functions in `backend/app/services/ai_extraction.py`
- Returns hardcoded recipe data
- Structure ready for real models

### Phase 1: Video Processing
```python
# Install: pip install yt-dlp
from app.services.ai_extraction import extract_video_recipe_from_url
# Extract audio and frames from video URL
```

### Phase 2: Speech-to-Text
```python
# Install: pip install openai-whisper
from app.services.ai_extraction import extract_audio_with_whisper
# Transcribe video narration to text
```

### Phase 3: OCR (Text Recognition)
```python
# Install: pip install easyocr
from app.services.ai_extraction import extract_text_with_ocr
# Read ingredient lists, cooking instructions from frames
```

### Phase 4: LLM Integration
```python
# Install: pip install openai (or anthropic)
from app.services.ai_extraction import structure_recipe_with_llm
# Parse extracted content into structured recipe
# Extract ingredients, quantities, macros, cooking times
```

### Example Implementation
```python
# backend/app/services/ai_extraction.py

async def extract_video_recipe_from_url(video_url, source_type="tiktok"):
    # 1. Download video
    video_path = await download_video(video_url)  # yt-dlp
    
    # 2. Extract audio
    audio_transcript = await extract_audio_with_whisper(video_path)  # Whisper
    
    # 3. Extract frames and OCR
    extracted_text = await extract_text_with_ocr(video_path)  # EasyOCR
    
    # 4. Structure with LLM
    recipe = await structure_recipe_with_llm(
        transcript=audio_transcript,
        extracted_text=extracted_text
    )  # GPT-4 or Claude
    
    return recipe
```

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI (async Python web framework)
- **Database**: PostgreSQL (production DB)
- **ORM**: SQLAlchemy 2.0
- **Auth**: JWT (python-jose) + Bcrypt
- **Validation**: Pydantic

### Frontend
- **Framework**: Flutter 3.13+
- **State Management**: Riverpod
- **HTTP**: Dio
- **Storage**: Shared Preferences (local)
- **Calendar**: table_calendar

### DevOps (Future)
- Docker for containerization
- GitHub Actions for CI/CD
- AWS/Heroku for deployment

## 📝 Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:pass@localhost:5432/db
SECRET_KEY=min-32-character-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=True
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
CORS_ORIGINS=["http://localhost:3000","http://localhost:8081"]
```

## 🐛 Common Issues

### PostgreSQL Connection Error
```
Error: could not connect to server: Connection refused

Solution:
- Ensure PostgreSQL service is running
- Check DATABASE_URL format
- Verify database exists: psql -U postgres -c "SELECT datname FROM pg_database;"
```

### CORS Error in Flutter
```
Error: Access to XMLHttpRequest blocked by CORS policy

Solution:
- Verify CORS_ORIGINS in .env includes Flutter app URL
- For local testing: add "http://localhost:8081" to CORS_ORIGINS
```

### Flutter HTTP Connection Refused
```
Error: Failed to connect to localhost:8000

Solution:
- Backend must be running on port 8000
- Update api_service.dart baseUrl to match backend address
- For Android emulator: use 10.0.2.2 instead of localhost
```

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Flutter Documentation](https://flutter.dev/docs)
- [Riverpod Guide](https://riverpod.dev/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Whisper API](https://github.com/openai/whisper)
- [EasyOCR](https://github.com/JaidedAI/EasyOCR)

## 🚀 Next Steps

1. **Database Setup**: Install PostgreSQL and create `nutriflow_db`
2. **Backend Start**: Run `uvicorn app.main:app --reload`
3. **Frontend Setup**: Run `flutter pub get && flutter run`
4. **Test APIs**: Visit http://localhost:8000/docs
5. **Implement Features**: Fill in TODO comments in code
6. **AI Integration**: Replace mock functions with real models
7. **Deploy**: Containerize and deploy to cloud platform

## 📄 License

MIT License - Feel free to use for personal/commercial projects

## 👨‍💻 Support

For issues or questions:
1. Check the troubleshooting section
2. Review code comments and TODOs
3. Check API documentation at /docs endpoint
4. Review test examples in schemas

---

**Built with ❤️ for your health and fitness journey**
