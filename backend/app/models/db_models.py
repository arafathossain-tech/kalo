"""
SQLAlchemy ORM models for database entities
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, JSON, Text
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    """User account model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    name = Column(String(255), nullable=False)
    avatar_url = Column(String(500), nullable=True)
    age = Column(Integer, nullable=True)
    goal = Column(String(255), nullable=True)  # e.g., "weight_loss", "muscle_gain"
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    recipes = relationship("Recipe", back_populates="user", cascade="all, delete-orphan")
    meals = relationship("MealPlan", back_populates="user", cascade="all, delete-orphan")
    workouts = relationship("Workout", back_populates="user", cascade="all, delete-orphan")
    grocery_lists = relationship("GroceryList", back_populates="user", cascade="all, delete-orphan")


class Recipe(Base):
    """Recipe model"""
    __tablename__ = "recipes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    ingredients = Column(JSON, nullable=False)  # List of ingredients
    steps = Column(JSON, nullable=False)  # List of cooking steps
    calories = Column(Float, nullable=True)
    macros = Column(JSON, nullable=True)  # {"protein": 25, "carbs": 50, "fat": 15}
    source_url = Column(String(500), nullable=True)  # Original video URL if imported
    source_type = Column(String(50), nullable=True)  # "tiktok", "instagram", "manual"
    image_url = Column(String(500), nullable=True)
    prep_time_minutes = Column(Integer, nullable=True)
    cook_time_minutes = Column(Integer, nullable=True)
    servings = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="recipes")
    meal_items = relationship("MealItem", back_populates="recipe", cascade="all, delete-orphan")
    grocery_items = relationship("GroceryItem", back_populates="recipe", cascade="all, delete-orphan")


class MealPlan(Base):
    """Weekly meal plan model"""
    __tablename__ = "meal_plans"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    week_start_date = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="meals")
    meal_items = relationship("MealItem", back_populates="meal_plan", cascade="all, delete-orphan")
    grocery_list = relationship("GroceryList", back_populates="meal_plan", uselist=False)


class MealItem(Base):
    """Individual meal item in a meal plan"""
    __tablename__ = "meal_items"
    
    id = Column(Integer, primary_key=True, index=True)
    meal_plan_id = Column(Integer, ForeignKey("meal_plans.id"), nullable=False)
    recipe_id = Column(Integer, ForeignKey("recipes.id"), nullable=False)
    day_of_week = Column(Integer, nullable=False)  # 0=Monday to 6=Sunday
    meal_type = Column(String(50), nullable=False)  # "breakfast", "lunch", "dinner", "snack"
    servings = Column(Float, default=1.0)
    
    # Relationships
    meal_plan = relationship("MealPlan", back_populates="meal_items")
    recipe = relationship("Recipe", back_populates="meal_items")


class GroceryList(Base):
    """Generated grocery list from meal plan"""
    __tablename__ = "grocery_lists"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    meal_plan_id = Column(Integer, ForeignKey("meal_plans.id"), nullable=True)
    items = Column(JSON, nullable=False)  # List of grocery items
    is_completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="grocery_lists")
    meal_plan = relationship("MealPlan", back_populates="grocery_list")
    grocery_items = relationship("GroceryItem", back_populates="grocery_list", cascade="all, delete-orphan")


class GroceryItem(Base):
    """Individual grocery item"""
    __tablename__ = "grocery_items"
    
    id = Column(Integer, primary_key=True, index=True)
    grocery_list_id = Column(Integer, ForeignKey("grocery_lists.id"), nullable=False)
    recipe_id = Column(Integer, ForeignKey("recipes.id"), nullable=True)
    name = Column(String(255), nullable=False)
    quantity = Column(Float, nullable=False)
    unit = Column(String(50), nullable=False)  # "kg", "g", "ml", "piece"
    is_checked = Column(Boolean, default=False)
    
    # Relationships
    grocery_list = relationship("GroceryList", back_populates="grocery_items")
    recipe = relationship("Recipe", back_populates="grocery_items")


class Workout(Base):
    """Workout log entry"""
    __tablename__ = "workouts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    exercise_name = Column(String(255), nullable=False)
    sets = Column(Integer, nullable=False)
    reps = Column(Integer, nullable=False)
    weight = Column(Float, nullable=True)  # in kg
    weight_unit = Column(String(10), default="kg")
    notes = Column(Text, nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="workouts")
