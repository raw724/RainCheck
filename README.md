RainCheck: AI-Powered Rain Prediction System
RainCheck is a Python-based application designed to predict rain by analyzing weather radar imagery. It combines a deep learning model (VGG16-based) for image classification with a web scraping utility to fetch the latest data and a Tkinter graphical user interface (GUI) for an interactive user experience.

Key Features
Deep Learning Analysis: Uses a Convolutional Neural Network (VGG16 architecture) to classify radar images into "rain" or "no rain" categories.

Real-time Data Scraping: Automatically fetches the latest radar images from the Jersey Government weather website.

Interactive GUI: Includes an animated rain effect, image previews, and a user-friendly way to input dates for historical analysis.

Feedback Integration: Users can submit feedback directly through the app to improve prediction accuracy over time.

File Structure
output.py: The primary application script. It manages the Tkinter GUI, handles user inputs, and triggers the prediction logic.

rain.py: Contains the core machine learning logic, including model training (using historical data in Training data and Validation data folders) and the prediction function that calculates the probability of rain.

websiteGrabber.py: A utility script that uses BeautifulSoup to scrape and save the current weather radar image from gov.je as a PNG file named with the current date.

User Feedback.txt: A log file that records user-submitted feedback regarding the accuracy of predictions.

main.py: An auxiliary script used for early development testing, specifically for flower image classification as a proof-of-concept for the TensorFlow model.

Assets: UI components including cat.png, dog.png (mascots), and Picture1.png (logo).

System Requirements
To run this project, you need Python installed along with the following libraries:

tensorflow: For the deep learning model.

tkinter: For the GUI (standard in most Python installations).

requests & BeautifulSoup4: For web scraping.

PIL (Pillow) & numpy & pandas: For image processing and data management.

How to Use
Prepare the Data: Run websiteGrabber.py to ensure you have the most recent radar image saved in your directory.

Launch the App: Run output.py to open the main window.

Check Today's Forecast: The app automatically displays the prediction for the current date upon startup.

Historical Check: Enter a date (format: YYYY-MM-DD) in the input field and click "Predict Rain" to see if it rained on that day based on existing radar logs.

Submit Feedback: If a prediction seems incorrect, click the feedback button to log your observations.

Technical Implementation Details
Model: The system uses a transfer learning approach with VGG16, replacing the final layers with a Flatten layer and a Dense sigmoid layer for binary classification.

Image Processing: Radar images are rescaled (1/255.0) and resized to 256x256 pixels before being fed into the model.

Data Source: Images are sourced from https://www.gov.je/weather/radar/.
