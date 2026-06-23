# 📄 Document Scanner using OpenCV

A Python-based document scanner that detects a document in an image, applies perspective transformation, and generates a scanned black-and-white output similar to CamScanner.

## Features

* Image preprocessing with Gaussian Blur
* Edge detection using Canny
* Contour detection and polygon approximation
* Automatic document corner detection
* Perspective transformation
* Black-and-white scanned output

## Technologies Used

* Python
* OpenCV
* NumPy

## Pipeline

```
Input Image
↓
Resize
↓
Grayscale
↓
Gaussian Blur
↓
Canny Edge Detection
↓
Contour Detection
↓
Document Corner Detection
↓
Perspective Transform
↓
Thresholding
↓
Scanned Output
```

## Concepts Learned

* Image preprocessing
* Edge detection
* Contours
* Polygon approximation
* Perspective transformation
* Thresholding
* NumPy array operations

## Future Improvements

* Adaptive thresholding
* Dynamic output size
* Better contour selection
* Webcam support
* Save scanned image automatically

## Author

Tushar R.
B.Tech Mechanical Engineering, NSUT
Aspiring Robotics Engineer
