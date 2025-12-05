"""
Recipe management service
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Recipe
from app.schemas import RecipeCreate, RecipeFromVideo
from app.services.ai_extraction import extract_video_recipe_from_url


class RecipeService:
    """Service for recipe-related operations"""
    
    @staticmethod
    def create_recipe(db: Session, user_id: int, recipe_data: RecipeCreate) -> Recipe:
        """Create a new recipe"""
        db_recipe = Recipe(
            user_id=user_id,
            title=recipe_data.title,
            description=recipe_data.description,
            ingredients=recipe_data.ingredients,
            steps=recipe_data.steps,
            calories=recipe_data.calories,
            macros=recipe_data.macros,
            prep_time_minutes=recipe_data.prep_time_minutes,
            cook_time_minutes=recipe_data.cook_time_minutes,
            servings=recipe_data.servings,
        )
        db.add(db_recipe)
        db.commit()
        db.refresh(db_recipe)
        
        return db_recipe
    
    @staticmethod
    def create_recipe_from_video(db: Session, user_id: int, video_request: RecipeFromVideo) -> Recipe:
        """
        Create recipe by extracting from video URL
        
        Process:
        1. Extract recipe data from video (mock AI service)
        2. Save to database
        3. Return created recipe
        """
        # Extract recipe from video
        extracted_recipe = extract_video_recipe_from_url(
            video_request.video_url,
            video_request.source_type
        )
        
        if not extracted_recipe:
            raise ValueError("Failed to extract recipe from video")
        
        # Create recipe in database
        db_recipe = Recipe(
            user_id=user_id,
            title=extracted_recipe.title,
            ingredients=extracted_recipe.ingredients,
            steps=extracted_recipe.steps,
            calories=extracted_recipe.calories,
            macros=extracted_recipe.macros,
            prep_time_minutes=extracted_recipe.prep_time_minutes,
            cook_time_minutes=extracted_recipe.cook_time_minutes,
            source_url=video_request.video_url,
            source_type=video_request.source_type,
        )
        db.add(db_recipe)
        db.commit()
        db.refresh(db_recipe)
        
        return db_recipe
    
    @staticmethod
    def get_recipe(db: Session, recipe_id: int) -> Recipe:
        """Get recipe by ID"""
        recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
        if not recipe:
            raise ValueError(f"Recipe {recipe_id} not found")
        return recipe
    
    @staticmethod
    def get_user_recipes(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Recipe]:
        """Get all recipes for a user"""
        return db.query(Recipe).filter(Recipe.user_id == user_id).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_recipe(db: Session, recipe_id: int, user_id: int, recipe_data: RecipeCreate) -> Recipe:
        """Update a recipe"""
        recipe = RecipeService.get_recipe(db, recipe_id)
        
        # Verify ownership
        if recipe.user_id != user_id:
            raise ValueError("You don't have permission to update this recipe")
        
        # Update fields
        recipe.title = recipe_data.title
        recipe.description = recipe_data.description
        recipe.ingredients = recipe_data.ingredients
        recipe.steps = recipe_data.steps
        recipe.calories = recipe_data.calories
        recipe.macros = recipe_data.macros
        recipe.prep_time_minutes = recipe_data.prep_time_minutes
        recipe.cook_time_minutes = recipe_data.cook_time_minutes
        recipe.servings = recipe_data.servings
        
        db.add(recipe)
        db.commit()
        db.refresh(recipe)
        
        return recipe
    
    @staticmethod
    def delete_recipe(db: Session, recipe_id: int, user_id: int) -> bool:
        """Delete a recipe"""
        recipe = RecipeService.get_recipe(db, recipe_id)
        
        # Verify ownership
        if recipe.user_id != user_id:
            raise ValueError("You don't have permission to delete this recipe")
        
        db.delete(recipe)
        db.commit()
        return True
