
# Create usage examples and training script
examples_m1 = '''
"""
M1 Floor Plan Generator - Usage Examples
=========================================
"""

from m1_floorplan_generator import M1OptimizedFloorPlanGenerator, ModelConfig
import os

def example_1_quick_generation():
    """Example 1: Quick generation with default settings"""
    print("\\n" + "="*60)
    print("Example 1: Quick Floor Plan Generation")
    print("="*60)
    
    config = ModelConfig(output_size=512, num_inference_steps=20)
    generator = M1OptimizedFloorPlanGenerator(config)
    
    # Load model
    generator.load_base_model()
    
    # Generate
    prompt = "Modern 2-bedroom apartment floor plan with open kitchen"
    images = generator.generate_floor_plan(prompt, num_images=1, seed=42)
    
    images[0].save("quick_floorplan.png")
    print("✅ Saved: quick_floorplan.png")


def example_2_multiple_variations():
    """Example 2: Generate multiple style variations"""
    print("\\n" + "="*60)
    print("Example 2: Multiple Style Variations")
    print("="*60)
    
    config = ModelConfig(output_size=512, num_inference_steps=25)
    generator = M1OptimizedFloorPlanGenerator(config)
    generator.load_base_model()
    
    prompts = [
        "Minimalist single-story house blueprint with 3 bedrooms",
        "Traditional Victorian floor plan with separate dining room",
        "Modern loft apartment with open concept design",
        "Contemporary split-level house with home office"
    ]
    
    for i, prompt in enumerate(prompts):
        print(f"\\nGenerating: {prompt}")
        images = generator.generate_floor_plan(prompt, seed=i*10)
        images[0].save(f"variation_{i+1}.png")
        print(f"✅ Saved: variation_{i+1}.png")


def example_3_high_quality():
    """Example 3: High-quality generation (slower)"""
    print("\\n" + "="*60)
    print("Example 3: High-Quality Generation")
    print("="*60)
    
    config = ModelConfig(
        output_size=768,  # Larger size
        num_inference_steps=50,  # More steps for quality
        guidance_scale=9.0  # Stronger prompt adherence
    )
    
    generator = M1OptimizedFloorPlanGenerator(config)
    generator.load_base_model()
    
    prompt = """Luxury 4-bedroom penthouse floor plan with:
    - Master suite with walk-in closet and ensuite bathroom
    - Open concept kitchen and living room
    - Two additional bedrooms with shared bathroom
    - Home office
    - Large balcony
    - Modern architectural style with clean lines"""
    
    images = generator.generate_floor_plan(
        prompt=prompt,
        negative_prompt="cluttered, cramped, poor layout",
        seed=42
    )
    
    images[0].save("luxury_floorplan_hq.png")
    print("✅ Saved: luxury_floorplan_hq.png")


def example_4_fast_prototyping():
    """Example 4: Fast prototyping mode (lower quality, faster)"""
    print("\\n" + "="*60)
    print("Example 4: Fast Prototyping Mode")
    print("="*60)
    
    config = ModelConfig(
        output_size=256,  # Smaller for speed
        num_inference_steps=10,  # Fewer steps
        guidance_scale=7.0
    )
    
    generator = M1OptimizedFloorPlanGenerator(config)
    generator.load_base_model()
    
    # Generate many variations quickly
    base_prompt = "floor plan"
    room_configs = [
        "with 1 bedroom and 1 bathroom",
        "with 2 bedrooms and 1 bathroom",
        "with 2 bedrooms and 2 bathrooms",
        "with 3 bedrooms and 2 bathrooms",
    ]
    
    for i, rooms in enumerate(room_configs):
        prompt = f"{base_prompt} {rooms}"
        images = generator.generate_floor_plan(prompt, seed=i)
        images[0].save(f"prototype_{i+1}.png")
        print(f"✅ Generated: prototype_{i+1}.png - {rooms}")


def example_5_with_dataset():
    """Example 5: Load and analyze the dataset"""
    print("\\n" + "="*60)
    print("Example 5: Dataset Integration")
    print("="*60)
    
    config = ModelConfig()
    generator = M1OptimizedFloorPlanGenerator(config)
    
    # Load dataset
    if generator.load_dataset():
        print("\\nDataset loaded successfully!")
        
        # Analyze structure
        if generator.dataset_handler.dataset:
            dataset = generator.dataset_handler.dataset
            print(f"\\nDataset info:")
            print(f"- Splits: {list(dataset.keys())}")
            if 'train' in dataset:
                print(f"- Training samples: {len(dataset['train'])}")
        
        # Get training pairs
        pairs = generator.dataset_handler.get_training_pairs(max_samples=5)
        print(f"\\nExtracted {len(pairs)} sample pairs for inspection")
    else:
        print("Dataset loading failed. Make sure you're logged in:")
        print("Run: huggingface-cli login")


def example_6_batch_generation():
    """Example 6: Batch generation for efficiency"""
    print("\\n" + "="*60)
    print("Example 6: Batch Generation")
    print("="*60)
    
    config = ModelConfig(output_size=384, num_inference_steps=15)
    generator = M1OptimizedFloorPlanGenerator(config)
    generator.load_base_model()
    
    # Generate multiple images from same prompt
    prompt = "Cozy studio apartment floor plan with efficient space usage"
    
    num_variations = 4
    images = generator.generate_floor_plan(
        prompt=prompt,
        num_images=num_variations,
        seed=None  # Random each time
    )
    
    for i, img in enumerate(images):
        img.save(f"batch_output_{i+1}.png")
        print(f"✅ Saved: batch_output_{i+1}.png")


if __name__ == "__main__":
    print("="*60)
    print("M1 Floor Plan Generator - Examples")
    print("="*60)
    
    # Choose which examples to run
    # Uncomment the ones you want to test
    
    example_1_quick_generation()
    # example_2_multiple_variations()
    # example_3_high_quality()  # Warning: This takes longer!
    # example_4_fast_prototyping()
    # example_5_with_dataset()
    # example_6_batch_generation()
    
    print("\\n" + "="*60)
    print("Examples completed!")
    print("="*60)
'''

with open('examples_m1.py', 'w') as f:
    f.write(examples_m1)

print("✅ Created: examples_m1.py")
