import requests
from bs4 import BeautifulSoup
from datetime import datetime
import os
from urllib.parse import urljoin

# Function to extract the second image URL using BeautifulSoup
def extract_chosen_image_url(url):
    # Fetch the HTML content of the webpage
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')

    # Find all image elements (<img> tags)
    images = soup.find_all('img')

    # Check if there are at least two images
    if len(images) >= 2 and 'src' in images[1].attrs:
        # Return the absolute URL of the second image
        return urljoin(url, images[12]['src'])
    return None 

# Function to download and save the second image as PNG with YYYY-MM-DD filename
def download_chosen_image(image_url, folder_path):
    if image_url:
        # Get the current date in YYYY-MM-DD format
        current_date = datetime.now().strftime('%Y-%m-%d')

        # Define the file path for the image
        file_name = f"{current_date}.png"
        file_path = os.path.join(folder_path, file_name)

        # Ensure the directory exists
        os.makedirs(folder_path, exist_ok=True)

        try:
            # Fetch the image content from the URL
            image_data = requests.get(image_url).content

            # Save the image data to a file
            with open(file_path, 'wb') as image_file:
                image_file.write(image_data)

            print(f"Image saved: {file_path}")

        except Exception as e:
            print(f"Failed to download {image_url}: {e}")
    else:
        print("No image found on the page.")

# Example usage
url = 'https://www.gov.je/weather/radar/'  # Replace with your target website

# Extract the second image URL from the website
image_url = extract_chosen_image_url(url)

# Specify the path to your pre-existing folder
folder_path = r'C:\Users\Russell Walton\OneDrive - Government of Jersey Education Department\rain_images'  # Replace with your folder path

# Download and save the second image
download_chosen_image(image_url, folder_path)