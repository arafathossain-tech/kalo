"""
Grocery list routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.middleware.jwt_auth import get_current_user
from app.schemas import TokenData, GroceryListResponse, GroceryListUpdate
from app.services.grocery_service import GroceryListService

router = APIRouter(prefix="/api/grocery", tags=["grocery"])


@router.post("/generate/{plan_id}", response_model=GroceryListResponse)
async def generate_grocery_list(
    plan_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Generate grocery list from a meal plan
    
    Process:
    1. Get all meals from the plan
    2. Aggregate ingredients
    3. Group by ingredient name
    4. Return shopping list with quantities
    
    TODO: Add smart features:
    - Unit conversion and consolidation
    - Bulk buying recommendations
    - Price estimation
    - Store-based organization
    """
    try:
        grocery_list = GroceryListService.generate_grocery_list(db, plan_id, current_user.user_id)
        return grocery_list
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("", response_model=List[GroceryListResponse])
async def get_grocery_lists(
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all grocery lists for current user"""
    grocery_lists = GroceryListService.get_user_grocery_lists(db, current_user.user_id)
    return grocery_lists


@router.get("/{list_id}", response_model=GroceryListResponse)
async def get_grocery_list(
    list_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific grocery list with all items"""
    try:
        grocery_list = GroceryListService.get_grocery_list(db, list_id)
        
        # Verify access
        if grocery_list.user_id != current_user.user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
        
        return grocery_list
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{list_id}", response_model=GroceryListResponse)
async def update_grocery_list(
    list_id: int,
    update_data: GroceryListUpdate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update grocery list (mark items, update status)"""
    try:
        grocery_list = GroceryListService.update_grocery_list(db, list_id, current_user.user_id, update_data)
        return grocery_list
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.put("/{list_id}/items/{item_id}/check")
async def check_grocery_item(
    list_id: int,
    item_id: int,
    is_checked: bool = True,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Check/uncheck a grocery item"""
    try:
        item = GroceryListService.check_grocery_item(db, item_id, list_id, current_user.user_id, is_checked)
        return {"message": f"Item {'checked' if is_checked else 'unchecked'}", "item": item}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.delete("/{list_id}")
async def delete_grocery_list(
    list_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a grocery list"""
    try:
        GroceryListService.delete_grocery_list(db, list_id, current_user.user_id)
        return {"message": "Grocery list deleted successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
