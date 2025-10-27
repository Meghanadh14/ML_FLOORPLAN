
# Create M1-specific requirements
m1_requirements = '''# M1 MacBook Floor Plan Generator - Requirements
# ================================================
# Optimized for Apple Silicon (M1/M2/M3)

# Core ML Libraries for M1
torch>=2.0.0  # PyTorch with MPS support
torchvision>=0.15.0

# Diffusion Models
diffusers>=0.25.0
transformers>=4.35.0
accelerate>=0.25.0

# Dataset Support
datasets>=2.14.0
huggingface-hub>=0.19.0

# Image Processing
Pillow>=10.0.0
opencv-python>=4.8.0

# Utilities
numpy>=1.24.0
pandas>=2.0.0
tqdm>=4.66.0
scipy>=1.11.0

# Optional: For advanced fine-tuning
# safetensors>=0.4.0
# peft>=0.7.0  # For LoRA fine-tuning
# xformers>=0.0.22  # Optional: faster attention (may not work on M1)
'''

with open('requirements_m1.txt', 'w') as f:
    f.write(m1_requirements)

print("✅ Created: requirements_m1.txt")

# Create installation guide
install_guide = '''# Installation Guide for M1 MacBook
# ===================================

## Prerequisites
- MacBook with Apple Silicon (M1/M2/M3)
- macOS 12.3 or later
- Python 3.9+ (arm64 version)
- At least 16GB RAM recommended

## Step 1: Install Homebrew (if not already installed)
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

## Step 2: Install Python and dependencies
```bash
brew install python@3.11
brew install cmake protobuf rust
```

## Step 3: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Activate virtual environment
```

## Step 4: Install PyTorch with MPS Support
```bash
pip3 install --pre torch torchvision torchaudio --index-url https://download.pytorch.org/whl/nightly/cpu
```

## Step 5: Install Other Requirements
```bash
pip install -r requirements_m1.txt
```

## Step 6: Login to Hugging Face (Required for Dataset Access)
```bash
huggingface-cli login
# Enter your Hugging Face token when prompted
```

## Step 7: Test the Installation
```bash
python -c "import torch; print(f'MPS Available: {torch.backends.mps.is_available()}')"
```

Expected output: `MPS Available: True`

## Step 8: Run the Model
```bash
python m1_floorplan_generator.py
```

## Troubleshooting

### Issue: MPS not available
**Solution**: Make sure you have macOS 12.3+ and PyTorch 2.0+

### Issue: Out of memory errors
**Solutions**:
1. Reduce output_size to 256 or 384
2. Enable more aggressive memory optimizations
3. Close other applications

### Issue: Slow generation
**Solutions**:
1. Reduce num_inference_steps (try 10-15)
2. Use smaller image sizes (256x256 or 384x384)
3. Enable attention slicing (already enabled by default)

### Issue: Dataset loading fails
**Solution**: Run `huggingface-cli login` and enter your token

## Performance Tips for M1

1. **Optimal Image Sizes**: 256x256, 384x384, or 512x512
2. **Inference Steps**: 15-25 steps (balance quality/speed)
3. **Batch Size**: 1 (M1 has limited VRAM)
4. **Float Precision**: Use float32 (fp16 not well supported on MPS yet)
5. **Close Background Apps**: Free up RAM for better performance

## Expected Performance (M1 Base 8GB)
- 256x256: ~5-8 seconds per image
- 512x512: ~15-20 seconds per image
- 768x768: ~40-60 seconds per image

## Expected Performance (M1 Pro/Max 16GB+)
- 256x256: ~3-5 seconds per image
- 512x512: ~10-15 seconds per image
- 768x768: ~25-35 seconds per image
'''

with open('INSTALL_M1.md', 'w') as f:
    f.write(install_guide)

print("✅ Created: INSTALL_M1.md")
