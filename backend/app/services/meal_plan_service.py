"""
Meal planner service
"""
from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from app.models import MealPlan, MealItem, Recipe, GroceryList, GroceryItem
from app.schemas import MealPlanCreate, MealItemCreate


class MealPlanService:
    """Service for meal plan operations"""
    
    @staticmethod
    def create_meal_plan(db: Session, user_id: int, plan_data: MealPlanCreate) -> MealPlan:
        """Create a new weekly meal plan"""
        meal_plan = MealPlan(
            user_id=user_id,
            week_start_date=plan_data.week_start_date
        )
        db.add(meal_plan)
        db.flush()  # Get the ID without committing
        
        # Add meal items
        for item in plan_data.meal_items:
            meal_item = MealItem(
                meal_plan_id=meal_plan.id,
                recipe_id=item.recipe_id,
                day_of_week=item.day_of_week,
                meal_type=item.meal_type,
                servings=item.servings
            )
            db.add(meal_item)
        
        db.commit()
        db.refresh(meal_plan)
        
        return meal_plan
    
    @staticmethod
    def get_meal_plan(db: Session, plan_id: int) -> MealPlan:
        """Get meal plan by ID"""
        meal_plan = db.query(MealPlan).filter(MealPlan.id == plan_id).first()
        if not meal_plan:
            raise ValueError(f"Meal plan {plan_id} not found")
        return meal_plan
    
    @staticmethod
    def get_user_meal_plans(db: Session, user_id: int) -> List[MealPlan]:
        """Get all meal plans for a user"""
        return db.query(MealPlan).filter(MealPlan.user_id == user_id).all()
    
    @staticmethod
    def add_meal_to_plan(db: Session, plan_id: int, user_id: int, meal_item: MealItemCreate) -> MealItem:
        """Add a meal item to a plan"""
        # Verify ownership
        plan = MealPlanService.get_meal_plan(db, plan_id)
        if plan.user_id != user_id:
            raise ValueError("You don't have permission to modify this meal plan")
        
        # Create meal item
        db_meal_item = MealItem(
            meal_plan_id=plan_id,
            recipe_id=meal_item.recipe_id,
            day_of_week=meal_item.day_of_week,
            meal_type=meal_item.meal_type,
            servings=meal_item.servings
        )
        db.add(db_meal_item)
        db.commit()
        db.refresh(db_meal_item)
        
        return db_meal_item
    
    @staticmethod
    def remove_meal_from_plan(db: Session, meal_item_id: int, plan_id: int, user_id: int) -> bool:
        """Remove a meal item from a plan"""
        # Verify ownership
        plan = MealPlanService.get_meal_plan(db, plan_id)
        if plan.user_id != user_id:
            raise ValueError("You don't have permission to modify this meal plan")
        
        meal_item = db.query(MealItem).filter(MealItem.id == meal_item_id).first()
        if not meal_item:
            raise ValueError(f"Meal item {meal_item_id} not found")
        
        db.delete(meal_item)
        db.commit()
        
        return True
    
    @staticmethod
    def delete_meal_plan(db: Session, plan_id: int, user_id: int) -> bool:
        """Delete a meal plan"""
        plan = MealPlanService.get_meal_plan(db, plan_id)
        if plan.user_id != user_id:
            raise ValueError("You don't have permission to delete this meal plan")
        
        db.delete(plan)
        db.commit()
        return True
