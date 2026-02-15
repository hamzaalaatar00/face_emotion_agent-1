# Face Emotion Agent

## 🤖 About The Agent
This Face Emotion Agent is an intelligent AI system designed to **recognize and understand human facial expressions in real-time**. Built with powerful deep learning technology, it acts as a digital observer that can be taught to identify specific emotions from your own photo collections.

Unlike generic pre-trained models, this agent is designed for **personalization**. You can feed it your own data—photos of yourself expressing different feelings—and it will learn to detect those specific nuances. Whether for research, interactive applications, or just for fun, this agent provides a transparent, easy-to-use framework for teaching a computer how to "feel" what you feel.

## 🌟 Capabilities
It uses your webcam to "see" you and instantly tells you:
1.  **What emotion you are showing** (e.g., Happy, Sad, Neutral).
2.  **How confident it is** (e.g., "I'm 92% sure you're happy").

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)

## 🌟 Features

*   **Self-Cleaning Data Pipeline**: Automatically detects, crops, and processes faces from your raw photo collections.
*   **Manual Training**: You control the data. Feed it folders of images, and it trains itself to recognize *your* specific expressions (or any dataset you provide).
*   **Smart Fallback**: Handles difficult images (drawings, pre-cropped faces) gracefully, ensuring no data is left behind.
*   **Real-Time Detection**: Opens your webcam and overlays the predicted emotion and confidence score (accuracy rate) on your face.
*   **Auto-Adaptation**: Automatically detects new emotions in your dataset and rebuilds the AI model to match them.

## � Accuracy & Performance
The accuracy of the agent depends heavily on the **quality and quantity** of the data you provide.
*   **Typical Performance**: With 20-30 clear photos per emotion, you can expect **70-90% accuracy**.
*   **Factors**:
    *   **More Data** = Better Accuracy.
    *   **Diverse Angles** = Better Real-World Performance.
    *   **Consistent Lighting** = Faster Learning.
The agent will report its specific accuracy after every training session (e.g., `Training finished. Accuracy: 88.5%`).

## �🚀 Installation

1.  **Clone the repository** (or download the files).
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *Required libraries: `opencv-python`, `tensorflow`, `numpy`.*

## 🎮 How to Use

Double-click `run.bat` (Windows) or run:
```bash
python main.py
```

### 1. Training Mode
The agent will ask: `Do you want to train the agent? (y/n)`

*   **Type `y`** to enter training mode.
*   **Provide Data Path**: Enter the full path to your image folder.
    *   **Structure**: The folder must contain subfolders named after emotions.
        ```text
        C:/path/to/my_data/
        ├── happy/   (contains images of happy faces)
        ├── sad/     (contains images of sad faces)
        ├── angry/   (contains images of angry faces)
        └── ...
        ```
*   The agent will process the images, train the model, and save it to `models/model.h5`.

### 2. Live Detection Mode
If you choose `n` (or after training finishes):
*   A window will open showing your webcam feed.
*   The agent will detect your face and display the current emotion + confidence %.
*   **Press `q`** to quit.

## 🛠️ Troubleshooting

*   **"No faces detected"**: The agent tries to find faces using Haar Cascades. If it fails (e.g., on cartoons or cropped images), it will automatically fall back to using the full image, so your data is always used!
*   **"Unknown variable" error**: The agent automatically handles model rebuilding if you change your dataset (e.g., adding a new emotion like "Surprise").

## 📂 Project Structure

*   `main.py`: The heart of the application.
*   `src/data_manager.py`: Handles loading images, finding faces, and resizing.
*   `src/model.py`: The Convolutional Neural Network (CNN) brain.
*   `src/trainer.py`: Manages the training loop and saves the model.
*   `src/detector.py`: Runs the webcam and real-time inference.

---
*Created by Hamza's AI Assistant*
