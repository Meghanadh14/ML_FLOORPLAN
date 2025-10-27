"""
M1-Optimized Floor Plan Generator - API Server
==============================================
Integrated backend server combining M1 model with web interface
"""

import os
import json
import base64
import io
from pathlib import Path
from typing import Optional, Dict, Any, List
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
import uvicorn

# Import our M1-optimized model
from m1_floorplan_generator import M1OptimizedFloorPlanGenerator, ModelConfig

# Initialize FastAPI app
app = FastAPI(
    title="M1 Floor Plan Generator API",
    description="AI-powered floor plan generation optimized for Apple Silicon",
    version="1.0.0"
)

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global model instance
generator = None
output_dir = Path("generated_floorplans")
output_dir.mkdir(exist_ok=True)

# Pydantic models for API requests
class FloorPlanRequest(BaseModel):
    prompt: str
    negative_prompt: Optional[str] = None
    output_size: int = 512
    num_inference_steps: int = 20
    guidance_scale: float = 7.5
    seed: Optional[int] = None
    style: Optional[str] = "modern"
    room_types: Optional[List[str]] = None
    dimensions: Optional[Dict[str, int]] = None
    features: Optional[List[str]] = None

class AnalysisRequest(BaseModel):
    image_url: str
    requirements: str = "Check space efficiency and flow"

class GenerationResponse(BaseModel):
    success: bool
    message: str
    image_url: Optional[str] = None
    download_url: Optional[str] = None
    generation_time: Optional[float] = None

# Initialize the M1 model
@app.on_event("startup")
async def startup_event():
    """Initialize the M1-optimized model on startup"""
    global generator
    try:
        print("🚀 Initializing M1-Optimized Floor Plan Generator...")
        
        # Create configuration
        config = ModelConfig(
            output_size=512,
            num_inference_steps=20,
            enable_attention_slicing=True,
            enable_vae_slicing=True
        )
        
        # Initialize generator
        generator = M1OptimizedFloorPlanGenerator(config)
        
        # Load the model
        if generator.load_base_model():
            print("✅ M1 model loaded successfully!")
        else:
            print("❌ Failed to load M1 model!")
            
    except Exception as e:
        print(f"❌ Error initializing model: {e}")

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "M1-Optimized Floor Plan Generator API",
        "version": "1.0.0",
        "status": "running",
        "device": "mps" if generator else "unknown"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": generator is not None,
        "device": "mps" if generator else "unknown"
    }

@app.post("/api/generate", response_model=GenerationResponse)
async def generate_floor_plan(request: FloorPlanRequest):
    """Generate floor plan from text description"""
    if generator is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
        import time
        start_time = time.time()
        
        # Update model config if different parameters provided
        if request.output_size != generator.config.output_size:
            generator.config.output_size = request.output_size
        if request.num_inference_steps != generator.config.num_inference_steps:
            generator.config.num_inference_steps = request.num_inference_steps
        if request.guidance_scale != generator.config.guidance_scale:
            generator.config.guidance_scale = request.guidance_scale
        
        # Enhance prompt with additional context
        enhanced_prompt = enhance_prompt(request)
        
        print(f"🎨 Generating floor plan: {enhanced_prompt}")
        
        # Generate floor plan
        images = generator.generate_floor_plan(
            prompt=enhanced_prompt,
            negative_prompt=request.negative_prompt,
            num_images=1,
            seed=request.seed
        )
        
        # Save image
        timestamp = int(time.time())
        filename = f"floorplan_{timestamp}.png"
        filepath = output_dir / filename
        
        images[0].save(filepath)
        
        generation_time = time.time() - start_time
        
        # Create response
        response = GenerationResponse(
            success=True,
            message="Floor plan generated successfully!",
            image_url=f"/generated/{filename}",
            download_url=f"/api/download/{filename}",
            generation_time=generation_time
        )
        
        print(f"✅ Generated in {generation_time:.2f}s: {filename}")
        return response
        
    except Exception as e:
        print(f"❌ Generation error: {e}")
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

@app.get("/api/download/{filename}")
async def download_floor_plan(filename: str):
    """Download generated floor plan as PNG"""
    filepath = output_dir / filename
    
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(
        path=filepath,
        filename=filename,
        media_type="image/png"
    )

@app.get("/generated/{filename}")
async def serve_generated_image(filename: str):
    """Serve generated images for display"""
    filepath = output_dir / filename
    
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="Image not found")
    
    return FileResponse(filepath)

@app.post("/api/analyze")
async def analyze_floor_plan(request: AnalysisRequest):
    """Analyze uploaded floor plan (placeholder)"""
    return {
        "success": True,
        "message": "Analysis feature coming soon",
        "analysis": {
            "space_efficiency": "Good",
            "traffic_flow": "Optimal",
            "recommendations": ["Consider adding more natural light", "Optimize storage space"]
        }
    }

@app.get("/api/examples")
async def get_example_prompts():
    """Get example prompts for floor plan generation"""
    return {
        "examples": [
            {
                "title": "Modern Apartment",
                "prompt": "Modern 3-bedroom apartment with open concept kitchen and living room",
                "style": "modern",
                "features": ["open concept", "large windows"]
            },
            {
                "title": "Single Story House",
                "prompt": "Single-story house blueprint with 2 bathrooms and master suite",
                "style": "traditional",
                "features": ["master suite", "walk-in closet"]
            },
            {
                "title": "Minimalist Loft",
                "prompt": "Minimalist loft with industrial design and large windows",
                "style": "minimalist",
                "features": ["industrial style", "open spaces"]
            },
            {
                "title": "Luxury Penthouse",
                "prompt": "Luxury 4-bedroom penthouse with panoramic views and modern amenities",
                "style": "luxury",
                "features": ["panoramic views", "modern amenities"]
            }
        ]
    }

def enhance_prompt(request: FloorPlanRequest) -> str:
    """Enhance the prompt with additional context from request parameters"""
    prompt = request.prompt
    
    # Add style context
    if request.style:
        style_context = {
            "modern": "with clean lines and contemporary design",
            "traditional": "with classic architectural elements",
            "minimalist": "with simple, uncluttered design",
            "luxury": "with high-end finishes and premium features",
            "industrial": "with exposed materials and urban aesthetic"
        }
        if request.style in style_context:
            prompt += f" {style_context[request.style]}"
    
    # Add room types context
    if request.room_types:
        rooms = ", ".join(request.room_types)
        prompt += f" including {rooms}"
    
    # Add dimensions context
    if request.dimensions:
        dims = [f"{room} ({size} sq ft)" for room, size in request.dimensions.items()]
        prompt += f" with dimensions: {', '.join(dims)}"
    
    # Add features context
    if request.features:
        features = ", ".join(request.features)
        prompt += f" featuring {features}"
    
    # Ensure it's clearly a floor plan
    if "floor plan" not in prompt.lower() and "blueprint" not in prompt.lower():
        prompt += " floor plan"
    
    return prompt

# Mount static files for serving generated images
app.mount("/generated", StaticFiles(directory="generated_floorplans"), name="generated")

if __name__ == "__main__":
    print("🚀 Starting M1-Optimized Floor Plan Generator API Server...")
    print("📱 Frontend will be available at: http://localhost:3000")
    print("🔧 API will be available at: http://localhost:8000")
    print("📚 API docs available at: http://localhost:8000/docs")
    
    uvicorn.run(
        "api_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
