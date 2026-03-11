# RainCheck: AI-Powered Rain Prediction

**RainCheck** is a Python-based application that uses Deep Learning and web scraping to predict rain based on weather radar imagery. It features a custom-built GUI that displays real-time forecasts and historical weather analysis.

---

## Key Features
* **Deep Learning Engine:** Uses a **VGG16** Convolutional Neural Network (via TensorFlow/Keras) to analyze radar patterns.
* **Live Web Scraping:** Automatically fetches the latest radar data from the Jersey Government weather site.
* **Interactive UI:** A Tkinter-based dashboard featuring:
    * Real-time "Today's Forecast."
    * Historical data lookup by date.
    * Animated rain effects for positive predictions.
* **Feedback Loop:** A built-in system to collect user feedback to help refine model accuracy.

---

## File Structure

| File | Purpose |
| :--- | :--- |
| **`output.py`** | **Main Entry Point.** Launches the GUI and handles the user interface logic. |
| **`rain.py`** | The "Brain." Contains the ML model, training pipelines, and prediction logic. |
| **`websiteGrabber.py`** | Data utility that scrapes radar images from `gov.je` and archives them. |
| **`User Feedback.txt`** | Local database storing user-reported accuracy feedback. |
| **`main.py`** | Proof-of-concept script for image classification testing. |
| **`Assets/`** | Visual elements including `cat.png`, `dog.png`, and `Picture1.png`. |

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/RainCheck.git](https://github.com/your-username/RainCheck.git)
   cd RainCheck
