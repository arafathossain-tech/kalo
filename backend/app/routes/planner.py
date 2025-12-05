"""
Meal planner routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.middleware.jwt_auth import get_current_user
from app.schemas import TokenData, MealPlanCreate, MealPlanResponse, MealItemCreate, MealItemResponse
from app.services.meal_plan_service import MealPlanService

router = APIRouter(prefix="/api/planner", tags=["meal-planner"])


@router.post("", response_model=MealPlanResponse)
async def create_meal_plan(
    plan_data: MealPlanCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new weekly meal plan"""
    try:
        meal_plan = MealPlanService.create_meal_plan(db, current_user.user_id, plan_data)
        return meal_plan
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=List[MealPlanResponse])
async def get_meal_plans(
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all meal plans for current user"""
    meal_plans = MealPlanService.get_user_meal_plans(db, current_user.user_id)
    return meal_plans


@router.get("/{plan_id}", response_model=MealPlanResponse)
async def get_meal_plan(
    plan_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific meal plan with all meals"""
    try:
        meal_plan = MealPlanService.get_meal_plan(db, plan_id)
        
        # Verify access
        if meal_plan.user_id != current_user.user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
        
        return meal_plan
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/{plan_id}/meals", response_model=MealItemResponse)
async def add_meal_to_plan(
    plan_id: int,
    meal_item: MealItemCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Add a recipe to a meal plan for a specific day"""
    try:
        db_meal_item = MealPlanService.add_meal_to_plan(db, plan_id, current_user.user_id, meal_item)
        return db_meal_item
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.delete("/{plan_id}/meals/{meal_id}")
async def remove_meal_from_plan(
    plan_id: int,
    meal_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Remove a meal from the plan"""
    try:
        MealPlanService.remove_meal_from_plan(db, meal_id, plan_id, current_user.user_id)
        return {"message": "Meal removed from plan"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.delete("/{plan_id}")
async def delete_meal_plan(
    plan_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete an entire meal plan"""
    try:
        MealPlanService.delete_meal_plan(db, plan_id, current_user.user_id)
        return {"message": "Meal plan deleted successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.put("/{plan_id}/update")
async def update_meal_plan(
    plan_id: int,
    update_data: MealPlanCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update meal plan with new meals
    
    TODO: Implement efficient update logic:
    - Allow clearing and repopulating meals
    - Track changes for meal plan versions
    """
    try:
        # For now, delete old plan and create new one
        MealPlanService.delete_meal_plan(db, plan_id, current_user.user_id)
        new_plan = MealPlanService.create_meal_plan(db, current_user.user_id, update_data)
        return new_plan
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
