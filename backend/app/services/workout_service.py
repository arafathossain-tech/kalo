"""
Workout logging service
"""
from typing import List
from sqlalchemy.orm import Session
from app.models import Workout
from app.schemas import WorkoutCreate


class WorkoutService:
    """Service for workout-related operations"""
    
    @staticmethod
    def create_workout(db: Session, user_id: int, workout_data: WorkoutCreate) -> Workout:
        """Create a new workout log entry"""
        db_workout = Workout(
            user_id=user_id,
            exercise_name=workout_data.exercise_name,
            sets=workout_data.sets,
            reps=workout_data.reps,
            weight=workout_data.weight,
            weight_unit=workout_data.weight_unit,
            notes=workout_data.notes,
            duration_minutes=workout_data.duration_minutes
        )
        db.add(db_workout)
        db.commit()
        db.refresh(db_workout)
        
        return db_workout
    
    @staticmethod
    def get_workout(db: Session, workout_id: int) -> Workout:
        """Get workout by ID"""
        workout = db.query(Workout).filter(Workout.id == workout_id).first()
        if not workout:
            raise ValueError(f"Workout {workout_id} not found")
        return workout
    
    @staticmethod
    def get_user_workouts(db: Session, user_id: int, limit: int = 100) -> List[Workout]:
        """Get recent workouts for a user (ordered by date descending)"""
        return db.query(Workout).filter(
            Workout.user_id == user_id
        ).order_by(Workout.created_at.desc()).limit(limit).all()
    
    @staticmethod
    def delete_workout(db: Session, workout_id: int, user_id: int) -> bool:
        """Delete a workout entry"""
        workout = WorkoutService.get_workout(db, workout_id)
        
        if workout.user_id != user_id:
            raise ValueError("You don't have permission to delete this workout")
        
        db.delete(workout)
        db.commit()
        return True
