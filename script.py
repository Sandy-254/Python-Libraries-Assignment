import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    print(" Ubuntu-Inspired Image Fetcher")
    print('"I am because we are" — Let’s respectfully fetch and share images.\n')

    # Prompt user for image URL
    url = input("Enter the image URL: ").strip()

    # Directory to store images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Try fetching the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for bad responses

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename is missing, generate one
        if not filename or "." not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"Success! Image saved as: {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f" HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print(" Connection error — unable to reach the server.")
    except requests.exceptions.Timeout:
        print(" Request timed out — please try again later.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
