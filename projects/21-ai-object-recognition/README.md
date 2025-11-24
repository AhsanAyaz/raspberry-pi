# 🤖 AI Object Recognition

Real-time object detection using TensorFlow Lite and camera.

## Hardware

- Raspberry Pi 4 (4GB+ RAM recommended)
- Raspberry Pi Camera Module or USB webcam
- Optional: Coral USB Accelerator ($60) for 10x speedup

## Features

- Real-time object detection
- 80+ object classes (people, cars, animals, etc.)
- Bounding boxes and labels
- Confidence scores
- Custom model training
- Face detection/recognition
- Action recognition
- Web-based viewing
- Alert on specific objects

## Capabilities

### Detectable Objects
- **People**: Person detection, counting
- **Animals**: Dog, cat, bird, etc.
- **Vehicles**: Car, truck, bicycle, motorcycle
- **Objects**: Phone, laptop, bottle, book, etc.
- **Food**: Pizza, apple, sandwich, etc.
- **Total**: 80+ COCO classes

## Installation

```bash
# Install TensorFlow Lite
pip3 install tflite-runtime

# Or full TensorFlow (slower, more features)
pip3 install tensorflow

# Install OpenCV
pip3 install opencv-python

# Install other dependencies
pip3 install -r requirements.txt

# Download models
python3 download_models.py
```

## Models

### SSD MobileNet V2
- Fast and efficient
- Real-time on Pi 4
- Good accuracy
- ~5-10 FPS without accelerator

### YOLO (You Only Look Once)
- High accuracy
- Slower on Pi
- Multiple versions available

### EfficientDet
- Best accuracy/speed trade-off
- Good for Pi 4

### Custom Models
Train your own:
- Use Google Teachable Machine
- Or train with TensorFlow
- Convert to TFLite

## Usage

```bash
# Run object detection
python3 src/object_detection.py

# With web interface
python3 src/object_detection.py --web

# Save detections
python3 src/object_detection.py --save

# Alert on specific object
python3 src/object_detection.py --alert person --notify email

# With Coral accelerator
python3 src/object_detection.py --use-coral
```

## Configuration

```yaml
camera:
  resolution: [640, 480]
  framerate: 30
  rotation: 0

model:
  name: "ssd_mobilenet_v2"
  confidence_threshold: 0.5
  max_detections: 10

objects_of_interest:
  - "person"
  - "dog"
  - "car"

alerts:
  enabled: true
  objects: ["person"]
  notification: "email"
  cooldown: 300  # seconds

display:
  show_labels: true
  show_confidence: true
  show_fps: true
  box_color: [0, 255, 0]
  font_scale: 0.5
```

## Web Interface

Access at `http://raspberrypi.local:5000`

Features:
- Live camera feed
- Detected objects list
- Detection history
- Statistics (objects per hour)
- Model configuration
- Alert settings

## Use Cases

### Security
- Detect people on property
- Package delivery detection
- Vehicle tracking
- Animal detection

### Smart Home
- Presence detection
- Pet monitoring
- Elderly care
- Activity recognition

### Retail
- Customer counting
- Product recognition
- Shelf monitoring
- Queue detection

### Wildlife
- Animal identification
- Counting animals
- Behavior tracking
- Species identification

### Education
- Teaching AI/ML
- Computer vision projects
- Research projects
- Demos

## Performance

### Pi 4 (4GB)
- SSD MobileNet: 5-10 FPS
- YOLO: 1-3 FPS

### Pi 4 + Coral
- SSD MobileNet: 30+ FPS
- YOLO: 10-15 FPS

### Optimization Tips
- Use lower resolution
- Reduce framerate
- Skip frames
- Use Coral accelerator
- Optimize model

## Custom Training

### Train Your Own Model

1. **Collect Data**
   - Take 100-1000 photos of object
   - Various angles and lighting
   - Label with LabelImg tool

2. **Train**
   - Use Google Teachable Machine (easiest)
   - Or TensorFlow Object Detection API
   - Transfer learning from pretrained model

3. **Convert to TFLite**
   ```bash
   tflite_convert \
     --saved_model_dir=model \
     --output_file=model.tflite
   ```

4. **Deploy**
   - Copy to Pi
   - Update config
   - Test!

## Face Recognition

```yaml
face_recognition:
  enabled: true
  known_faces_dir: "faces/"
  recognition_threshold: 0.6
```

Add known faces:
```bash
# Take photos of person
python3 src/add_face.py --name "John"
# Takes 10 photos from different angles
```

Then system will recognize:
- "John detected"
- Unknown face detected
- Multiple people

## Advanced Features

### Action Recognition
- Detect activities
- Fall detection
- Gesture recognition
- Pose estimation

### Tracking
- Track objects across frames
- Count objects entering/leaving
- Path tracing
- Speed estimation

### 3D Depth
- With stereo cameras
- Depth maps
- Distance estimation

## Coral USB Accelerator

For serious performance:

**Cost**: $60
**Speed**: 10x faster inference
**Setup**:
```bash
# Install Edge TPU runtime
echo "deb https://packages.cloud.google.com/apt coral-edgetpu-stable main" | sudo tee /etc/apt/sources.list.d/coral-edgetpu.list
curl https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo apt-key add -
sudo apt-get update
sudo apt-get install libedgetpu1-std

# Install Python library
pip3 install pycoral
```

**Worth it if:**
- Need real-time FPS
- Multiple cameras
- Complex models
- Production use

## Privacy Considerations

- Process locally (no cloud)
- Optional: Blur faces
- Configurable recording
- Automatic data deletion
- Access controls

## Example Applications

### Smart Doorbell
- Detect person at door
- Send photo notification
- Face recognition for family
- Stranger alerts

### Pet Monitor
- Detect when pet is at door
- Track pet activity
- Alert if pet in forbidden area

### Wildlife Camera
- Identify animals
- Count visitors
- Track behavior
- Research data

### Package Detection
- Alert when package delivered
- Photo of delivery person
- Track package location
- Theft detection

## Technical Details

### How It Works

1. **Capture Frame**: Get image from camera
2. **Preprocessing**: Resize, normalize
3. **Inference**: Run through neural network
4. **Postprocessing**: Parse detections, filter by confidence
5. **Display**: Draw boxes and labels

### Model Architecture

SSD MobileNet:
- **Input**: 300x300 RGB image
- **Backbone**: MobileNet V2 (feature extraction)
- **Head**: SSD (bounding box prediction)
- **Output**: Class, box coordinates, confidence

### Optimization

- Quantization (INT8 instead of FP32)
- Pruning (remove unnecessary connections)
- Hardware acceleration (Coral, GPU)
- Frame skipping
- ROI processing (only detect in areas of interest)

## Troubleshooting

**Low FPS**
- Use lower resolution
- Use Coral accelerator
- Skip frames
- Use lighter model

**False Detections**
- Increase confidence threshold
- Use better model
- Improve lighting
- Add post-filtering

**High CPU Usage**
- Normal for AI inference
- Use Coral to offload
- Reduce framerate
- Optimize code

## Resources

- [TensorFlow Lite Models](https://www.tensorflow.org/lite/models)
- [Coral Projects](https://coral.ai/projects/)
- [OpenCV Tutorials](https://docs.opencv.org/master/d6/d00/tutorial_py_root.html)
- [COCO Dataset](https://cocodataset.org/)

## Requirements

- Pi 4 (2GB minimum, 4GB+ recommended)
- Camera
- Decent lighting
- Patience (training models takes time)
- Python knowledge
