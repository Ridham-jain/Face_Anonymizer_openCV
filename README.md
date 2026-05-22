# Face Anonymizer

A Python tool to automatically detect and blur faces in images, videos, or webcam streams using OpenCV and MediaPipe.

## Features

- Detects faces using MediaPipe’s face detection model.
- Blurs only the detected face regions for privacy.
- Supports processing:
  - Images
  - Videos
  - Live webcam feed
- Accepts file paths via command-line or interactively via a file dialog.

## Libraries Used

- [OpenCV](https://opencv.org/) (`cv2`) — for image/video processing and display
- [MediaPipe](https://mediapipe.dev/) — for face detection
- [tkinter](https://docs.python.org/3/library/tkinter.html) — for file dialogs (interactive file selection)


## Recommended Project Organization

- Store your input images and videos in the `data/` directory to keep things organized.

## Usage

### 1. Install dependencies

```bash
pip install opencv-python mediapipe
```

### 2. Run the script

#### **Image mode**

- **With file path:**
  ```bash
  python main.py --mode image --filePath "path/to/image.jpg"
  ```
- **Without file path (interactive dialog):**
  ```bash
  python main.py --mode image
  ```
  (A file dialog will appear for you to select an image.)

#### **Video mode**

- **With file path:**
  ```bash
  python main.py --mode video --filePath "path/to/video.mp4"
  ```
- **Without file path (interactive dialog):**
  ```bash
  python main.py --mode video
  ```
  (A file dialog will appear for you to select a video.)

#### **Webcam mode**

- Just run:
  ```bash
  python main.py
  ```
  or
  ```bash
  python main.py --mode webcam
  ```

### 3. Output

- Processed images and videos are saved in the `output/` directory.

## Notes

- If you do not provide a file path for image or video mode, a file dialog will prompt you to select a file.
- Press `q` to quit webcam mode.

## sample images
- input 
![alt text](demo/testimg.png)

- output 
![alt text](demo/image.png)