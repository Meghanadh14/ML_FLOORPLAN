# M1 Floor Plan Generator - Complete Web Application

A complete web application that combines the M1-optimized floor plan generator with a modern web interface. Generate architectural floor plans from text descriptions and download them as PNG files.

## 🚀 Quick Start

### Option 1: One-Command Start (Recommended)
```bash
python3 start_app.py
```

### Option 2: Manual Start
```bash
# Install dependencies
pip install -r requirements_web.txt

# Start the complete application
python3 web_server.py
```

The application will automatically:
- Start the API server on port 8000
- Start the web server on port 3000
- Open your browser to the application

## ✨ Features

### 🏗️ Smart Floor Plan Generation
- **Text-to-Image**: Generate floor plans from natural language descriptions
- **Style Options**: Modern, Traditional, Minimalist, Luxury, Industrial
- **Quality Settings**: Choose between speed and quality (256x256 to 768x768)
- **Special Features**: Open concept, large windows, balconies, walk-in closets

### 🎨 Modern Web Interface
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Generation**: Live progress updates during generation
- **Example Prompts**: Click-to-use example descriptions
- **Instant Download**: Download generated floor plans as PNG files

### ⚡ M1 Optimization
- **Metal Performance Shaders**: GPU acceleration on Apple Silicon
- **Memory Efficient**: Optimized for 8GB+ M1 MacBooks
- **Fast Generation**: 15-60 seconds depending on quality settings
- **Low Resource Usage**: Attention slicing and VAE slicing enabled

## 📁 Project Structure

```
├── m1_floorplan_generator.py    # Core M1-optimized model
├── api_server.py                # FastAPI backend server
├── web_server.py                # Web server launcher
├── start_app.py                 # One-command startup script
├── index.html                   # Frontend web interface
├── requirements_web.txt         # Complete dependencies
├── generated_floorplans/        # Generated images (auto-created)
└── README_INTEGRATED.md         # This file
```

## 🛠️ API Endpoints

### Generate Floor Plan
```
POST /api/generate
Content-Type: application/json

{
  "prompt": "Modern 3-bedroom apartment with open concept kitchen",
  "style": "modern",
  "output_size": 512,
  "num_inference_steps": 20,
  "features": ["open concept", "large windows"]
}
```

### Download Generated Image
```
GET /api/download/{filename}
```

### Health Check
```
GET /health
```

### Example Prompts
```
GET /api/examples
```

## 🎯 Usage Examples

### Basic Generation
1. Open the web interface at `http://localhost:3000`
2. Enter your floor plan description
3. Select style and quality settings
4. Click "Generate Floor Plan"
5. Download the result as PNG

### Advanced Options
- **Style**: Choose from Modern, Traditional, Minimalist, Luxury, or Industrial
- **Image Size**: 256x256 (fast), 512x512 (balanced), 768x768 (high quality)
- **Quality Level**: 10-50 inference steps
- **Features**: Add special features like open concept, balconies, etc.

### Example Prompts
- "Modern 3-bedroom apartment with open concept kitchen and living room"
- "Single-story house blueprint with 2 bathrooms and master suite"
- "Minimalist loft with industrial design and large windows"
- "Luxury 4-bedroom penthouse with panoramic views and modern amenities"

## ⚙️ Configuration

### Performance Settings
```python
# For M1 Base (8GB RAM)
config = ModelConfig(
    output_size=384,
    num_inference_steps=15,
    enable_attention_slicing=True,
    enable_vae_slicing=True
)

# For M1 Pro/Max (16GB+ RAM)
config = ModelConfig(
    output_size=768,
    num_inference_steps=30,
    guidance_scale=8.0
)
```

### Web Server Settings
- **API Port**: 8000 (configurable in api_server.py)
- **Web Port**: 3000 (configurable in web_server.py)
- **CORS**: Enabled for all origins (configure for production)

## 📊 Performance Benchmarks

| M1 Model | RAM | Image Size | Steps | Time | Quality |
|----------|-----|------------|-------|------|---------|
| M1 Base  | 8GB | 512x512    | 20    | 15-20s | Good |
| M1 Pro   | 16GB| 512x512    | 25    | 10-15s | Better |
| M1 Max   | 32GB| 768x768    | 30    | 25-35s | Excellent |

## 🔧 Troubleshooting

### Common Issues

#### "Cannot connect to API server"
- Make sure the API server is running on port 8000
- Check if another process is using port 8000
- Restart the application

#### "Model not loaded"
- Ensure PyTorch MPS is available: `python -c "import torch; print(torch.backends.mps.is_available())"`
- Check macOS version (requires 12.3+)
- Verify PyTorch version (requires 2.0+)

#### "Out of memory"
- Reduce image size to 256x256 or 384x384
- Reduce inference steps to 10-15
- Close other applications
- Enable both attention and VAE slicing

#### "Slow generation"
- Use smaller image sizes (256x256)
- Reduce inference steps (10-15)
- Check Activity Monitor for CPU/GPU usage
- Ensure MPS is being used (check console output)

### Debug Mode
```bash
# Run with debug output
python3 api_server.py --debug
```

## 🚀 Deployment

### Local Development
```bash
python3 start_app.py
```

### Production Deployment
1. Update CORS settings in `api_server.py`
2. Use a production WSGI server like Gunicorn
3. Serve static files with Nginx
4. Set up proper environment variables

### Docker Deployment
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements_web.txt .
RUN pip install -r requirements_web.txt

COPY . .
EXPOSE 8000 3000

CMD ["python", "web_server.py"]
```

## 📚 API Documentation

Once the server is running, visit:
- **Interactive API Docs**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly on M1 hardware
5. Submit a pull request

## 📄 License

MIT License - Free to use and modify

## 🙏 Acknowledgments

- **Stable Diffusion**: Base model by Stability AI
- **Diffusers**: Hugging Face library for diffusion models
- **FastAPI**: Modern web framework for Python APIs
- **Tailwind CSS**: Utility-first CSS framework
- **Apple Silicon**: Metal Performance Shaders optimization

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the API documentation
3. Check console output for error messages
4. Ensure all dependencies are installed correctly

---

