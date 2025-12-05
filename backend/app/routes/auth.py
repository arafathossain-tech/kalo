"""
Authentication routes: Login, Register, Token
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import UserCreate, UserLogin, Token, UserResponse
from app.services.user_service import UserService
from app.utils.auth import create_access_token

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=UserResponse)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user account
    
    - **email**: Valid email address (must be unique)
    - **password**: Minimum 8 characters
    - **name**: User's full name
    - **age**: Optional age
    - **goal**: Optional fitness goal (e.g., "weight_loss", "muscle_gain")
    """
    try:
        user = UserService.create_user(db, user_data)
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/login", response_model=Token)
async def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """
    Login with email and password
    
    Returns JWT access token on successful authentication
    """
    try:
        user = UserService.authenticate_user(db, credentials.email, credentials.password)
        
        # Create JWT token
        access_token = create_access_token(user.id, user.email)
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": user
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )


@router.post("/refresh", response_model=Token)
async def refresh_token(current_user_id: int, db: Session = Depends(get_db)):
    """
    Refresh JWT token
    
    TODO: Implement proper refresh token logic with rotation
    """
    try:
        user = UserService.get_user_by_id(db, current_user_id)
        access_token = create_access_token(user.id, user.email)
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": user
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )
