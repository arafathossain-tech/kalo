"""
Grocery list and shopping service
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import GroceryList, GroceryItem, MealPlan, MealItem, Recipe
from app.schemas import GroceryListUpdate


class GroceryListService:
    """Service for grocery list operations"""
    
    @staticmethod
    def generate_grocery_list(db: Session, plan_id: int, user_id: int) -> GroceryList:
        """
        Generate a grocery list from a meal plan
        
        Process:
        1. Get all meals in the plan
        2. Aggregate ingredients
        3. Group by ingredient name
        4. Create grocery list
        
        TODO: Add smart consolidation:
        - Combine similar ingredients (e.g., 2 tbsp sugar + 1 cup sugar = 1 cup + 2 tbsp)
        - Remove duplicates
        - Suggest bulk buying for frequent ingredients
        """
        # Verify ownership
        meal_plan = db.query(MealPlan).filter(MealPlan.id == plan_id).first()
        if not meal_plan:
            raise ValueError(f"Meal plan {plan_id} not found")
        
        if meal_plan.user_id != user_id:
            raise ValueError("You don't have permission to access this meal plan")
        
        # Get all meal items with recipes
        meal_items = db.query(MealItem).filter(MealItem.meal_plan_id == plan_id).all()
        
        # Aggregate ingredients
        ingredient_map: Dict[str, Dict[str, Any]] = {}
        
        for meal_item in meal_items:
            recipe = db.query(Recipe).filter(Recipe.id == meal_item.recipe_id).first()
            if not recipe:
                continue
            
            # Process ingredients for this recipe
            for ingredient in recipe.ingredients:
                name = ingredient.get("name", "").lower()
                quantity = ingredient.get("quantity", 1)
                unit = ingredient.get("unit", "piece")
                
                # Apply meal servings multiplier
                adjusted_quantity = quantity * meal_item.servings
                
                if name not in ingredient_map:
                    ingredient_map[name] = {
                        "quantity": adjusted_quantity,
                        "unit": unit,
                        "original_name": ingredient.get("name")
                    }
                else:
                    # Combine quantities (basic aggregation)
                    if ingredient_map[name]["unit"] == unit:
                        ingredient_map[name]["quantity"] += adjusted_quantity
                    else:
                        # Different units - just append as separate item
                        name = f"{name}_{unit}"
                        if name not in ingredient_map:
                            ingredient_map[name] = {
                                "quantity": adjusted_quantity,
                                "unit": unit,
                                "original_name": ingredient.get("name")
                            }
        
        # Create grocery list
        grocery_list = GroceryList(
            user_id=user_id,
            meal_plan_id=plan_id,
            items=list(ingredient_map.values())
        )
        
        db.add(grocery_list)
        db.flush()
        
        # Create grocery items
        for name, ingredient_data in ingredient_map.items():
            grocery_item = GroceryItem(
                grocery_list_id=grocery_list.id,
                name=ingredient_data["original_name"],
                quantity=ingredient_data["quantity"],
                unit=ingredient_data["unit"],
                is_checked=False
            )
            db.add(grocery_item)
        
        db.commit()
        db.refresh(grocery_list)
        
        return grocery_list
    
    @staticmethod
    def get_grocery_list(db: Session, list_id: int) -> GroceryList:
        """Get grocery list by ID"""
        grocery_list = db.query(GroceryList).filter(GroceryList.id == list_id).first()
        if not grocery_list:
            raise ValueError(f"Grocery list {list_id} not found")
        return grocery_list
    
    @staticmethod
    def get_user_grocery_lists(db: Session, user_id: int) -> List[GroceryList]:
        """Get all grocery lists for a user"""
        return db.query(GroceryList).filter(GroceryList.user_id == user_id).all()
    
    @staticmethod
    def update_grocery_list(db: Session, list_id: int, user_id: int, update_data: GroceryListUpdate) -> GroceryList:
        """Update grocery list"""
        grocery_list = GroceryListService.get_grocery_list(db, list_id)
        
        if grocery_list.user_id != user_id:
            raise ValueError("You don't have permission to modify this grocery list")
        
        if update_data.items is not None:
            grocery_list.items = update_data.items
        
        if update_data.is_completed is not None:
            grocery_list.is_completed = update_data.is_completed
        
        db.add(grocery_list)
        db.commit()
        db.refresh(grocery_list)
        
        return grocery_list
    
    @staticmethod
    def check_grocery_item(db: Session, item_id: int, list_id: int, user_id: int, is_checked: bool) -> GroceryItem:
        """Check/uncheck a grocery item"""
        grocery_list = GroceryListService.get_grocery_list(db, list_id)
        
        if grocery_list.user_id != user_id:
            raise ValueError("You don't have permission to modify this grocery list")
        
        item = db.query(GroceryItem).filter(GroceryItem.id == item_id).first()
        if not item:
            raise ValueError(f"Grocery item {item_id} not found")
        
        item.is_checked = is_checked
        db.add(item)
        db.commit()
        db.refresh(item)
        
        return item
    
    @staticmethod
    def delete_grocery_list(db: Session, list_id: int, user_id: int) -> bool:
        """Delete a grocery list"""
        grocery_list = GroceryListService.get_grocery_list(db, list_id)
        
        if grocery_list.user_id != user_id:
            raise ValueError("You don't have permission to delete this grocery list")
        
        db.delete(grocery_list)
        db.commit()
        return True
