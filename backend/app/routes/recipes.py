"""
Recipe management routes
"""
from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile, Form
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.middleware.jwt_auth import get_current_user
from app.schemas import TokenData, RecipeCreate, RecipeFromVideo, RecipeResponse
from app.services.recipe_service import RecipeService
from app.services.ai_extraction import process_uploaded_video

router = APIRouter(prefix="/api/recipes", tags=["recipes"])


@router.post("", response_model=RecipeResponse)
async def create_recipe(
    recipe_data: RecipeCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new recipe manually"""
    try:
        recipe = RecipeService.create_recipe(db, current_user.user_id, recipe_data)
        return recipe
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/import-video", response_model=RecipeResponse)
async def import_recipe_from_video(
    request: RecipeFromVideo,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Import recipe from TikTok/Instagram video URL
    
    Process:
    1. Mock AI extracts recipe from video (future: Whisper + OCR + LLM)
    2. Save recipe to database
    3. Return created recipe
    
    NOTE: Currently uses mock AI - will be enhanced with real models later
    """
    try:
        recipe = RecipeService.create_recipe_from_video(db, current_user.user_id, request)
        return recipe
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/upload-video", response_model=RecipeResponse)
async def upload_video_file(
    file: UploadFile = File(...),
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Upload a video file directly
    
    TODO: Implement file upload handling:
    1. Save file to temporary storage
    2. Process video with mock AI
    3. Extract recipe
    4. Save to database
    
    File size limit: 100MB
    Supported formats: MP4, MOV, AVI
    """
    try:
        # Validate file type
        if file.content_type not in ["video/mp4", "video/quicktime", "video/x-msvideo"]:
            raise ValueError("Unsupported video format. Use MP4, MOV, or AVI.")
        
        # TODO: Save uploaded file and process
        raise NotImplementedError("File upload not yet implemented. Use import-video endpoint instead.")
    
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=List[RecipeResponse])
async def get_recipes(
    skip: int = 0,
    limit: int = 100,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all recipes for current user"""
    recipes = RecipeService.get_user_recipes(db, current_user.user_id, skip, limit)
    return recipes


@router.get("/{recipe_id}", response_model=RecipeResponse)
async def get_recipe(
    recipe_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific recipe by ID"""
    try:
        recipe = RecipeService.get_recipe(db, recipe_id)
        
        # Verify access
        if recipe.user_id != current_user.user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
        
        return recipe
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{recipe_id}", response_model=RecipeResponse)
async def update_recipe(
    recipe_id: int,
    recipe_data: RecipeCreate,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a recipe"""
    try:
        recipe = RecipeService.update_recipe(db, recipe_id, current_user.user_id, recipe_data)
        return recipe
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.delete("/{recipe_id}")
async def delete_recipe(
    recipe_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a recipe"""
    try:
        RecipeService.delete_recipe(db, recipe_id, current_user.user_id)
        return {"message": "Recipe deleted successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN if "permission" in str(e).lower() else status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
