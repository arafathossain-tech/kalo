"""
Workout logging routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.middleware.jwt_auth import get_current_user
from app.schemas import TokenData, WorkoutCreate, WorkoutResponse
from app.services.workout_service import WorkoutService

router = APIRouter(prefix="/api/workouts", tags=["workouts"])


@router.post("", response_model=WorkoutResponse)
async def log_workout(
    workout_data: WorkoutCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Log a new workout session"""
    try:
        workout = WorkoutService.create_workout(db, current_user.user_id, workout_data)
        return workout
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=List[WorkoutResponse])
async def get_workouts(
    limit: int = 100,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get recent workout logs for current user (most recent first)"""
    workouts = WorkoutService.get_user_workouts(db, current_user.user_id, limit)
    return workouts


@router.get("/{workout_id}", response_model=WorkoutResponse)
async def get_workout(
    workout_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific workout log"""
    try:
        workout = WorkoutService.get_workout(db, workout_id)
        
        # Verify access
        if workout.user_id != current_user.user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
        
        return workout
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.delete("/{workout_id}")
async def delete_workout(
    workout_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a workout log entry"""
    try:
        WorkoutService.delete_workout(db, workout_id, current_user.user_id)
        return {"message": "Workout deleted successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
