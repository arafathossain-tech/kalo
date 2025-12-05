"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field, validator
from typing import List, Optional, Dict, Any
from datetime import datetime


# ==================== User Schemas ====================

class UserCreate(BaseModel):
    """Schema for creating a new user"""
    email: EmailStr
    password: str = Field(..., min_length=8)
    name: str
    age: Optional[int] = None
    goal: Optional[str] = None  # "weight_loss", "muscle_gain", "maintenance"


class UserLogin(BaseModel):
    """Schema for user login"""
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    """Schema for updating user profile"""
    name: Optional[str] = None
    avatar_url: Optional[str] = None
    age: Optional[int] = None
    goal: Optional[str] = None


class UserResponse(BaseModel):
    """Schema for user response"""
    id: int
    email: str
    name: str
    avatar_url: Optional[str]
    age: Optional[int]
    goal: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Authentication Schemas ====================

class Token(BaseModel):
    """JWT token response"""
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class TokenData(BaseModel):
    """JWT token payload data"""
    user_id: int
    email: str


# ==================== Recipe Schemas ====================

class RecipeBase(BaseModel):
    """Base recipe schema"""
    title: str
    description: Optional[str] = None
    ingredients: List[Dict[str, Any]]  # [{"name": "flour", "quantity": 2, "unit": "cups"}]
    steps: List[str]
    calories: Optional[float] = None
    macros: Optional[Dict[str, float]] = None  # {"protein": 25, "carbs": 50, "fat": 15}
    prep_time_minutes: Optional[int] = None
    cook_time_minutes: Optional[int] = None
    servings: int = 1


class RecipeCreate(RecipeBase):
    """Schema for creating a recipe"""
    pass


class RecipeFromVideo(BaseModel):
    """Schema for importing recipe from video URL"""
    video_url: str
    source_type: str = "tiktok"  # "tiktok" or "instagram"


class RecipeResponse(RecipeBase):
    """Schema for recipe response"""
    id: int
    user_id: int
    source_url: Optional[str]
    source_type: Optional[str]
    image_url: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Meal Plan Schemas ====================

class MealItemCreate(BaseModel):
    """Schema for creating a meal item"""
    recipe_id: int
    day_of_week: int  # 0=Monday to 6=Sunday
    meal_type: str  # "breakfast", "lunch", "dinner", "snack"
    servings: float = 1.0


class MealItemResponse(BaseModel):
    """Schema for meal item response"""
    id: int
    recipe_id: int
    day_of_week: int
    meal_type: str
    servings: float
    recipe: Optional[RecipeResponse]
    
    class Config:
        from_attributes = True


class MealPlanCreate(BaseModel):
    """Schema for creating a meal plan"""
    week_start_date: datetime
    meal_items: List[MealItemCreate] = []


class MealPlanResponse(BaseModel):
    """Schema for meal plan response"""
    id: int
    user_id: int
    week_start_date: datetime
    meal_items: List[MealItemResponse]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Grocery List Schemas ====================

class GroceryItemResponse(BaseModel):
    """Schema for grocery item response"""
    id: int
    name: str
    quantity: float
    unit: str
    is_checked: bool
    
    class Config:
        from_attributes = True


class GroceryListResponse(BaseModel):
    """Schema for grocery list response"""
    id: int
    user_id: int
    meal_plan_id: Optional[int]
    items: List[GroceryItemResponse]
    is_completed: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class GroceryListUpdate(BaseModel):
    """Schema for updating grocery list"""
    items: Optional[List[Dict[str, Any]]] = None
    is_completed: Optional[bool] = None


# ==================== Workout Schemas ====================

class WorkoutCreate(BaseModel):
    """Schema for creating a workout log entry"""
    exercise_name: str
    sets: int = Field(..., gt=0)
    reps: int = Field(..., gt=0)
    weight: Optional[float] = None
    weight_unit: str = "kg"
    notes: Optional[str] = None
    duration_minutes: Optional[int] = None


class WorkoutResponse(BaseModel):
    """Schema for workout response"""
    id: int
    user_id: int
    exercise_name: str
    sets: int
    reps: int
    weight: Optional[float]
    weight_unit: str
    notes: Optional[str]
    duration_minutes: Optional[int]
    created_at: datetime
    
    class Config:
        from_attributes = True


# ==================== AI Extraction Schemas ====================

class VideoExtractionRequest(BaseModel):
    """Schema for video extraction request"""
    video_url: str
    source_type: str = "tiktok"


class ExtractedRecipeData(BaseModel):
    """Schema for extracted recipe data from video
    
    This is returned by the mock AI extraction service
    and will be populated by Whisper + OCR + LLM in future versions
    """
    title: str
    ingredients: List[Dict[str, Any]]
    steps: List[str]
    calories: Optional[float] = None
    macros: Optional[Dict[str, float]] = None
    prep_time_minutes: Optional[int] = None
    cook_time_minutes: Optional[int] = None
