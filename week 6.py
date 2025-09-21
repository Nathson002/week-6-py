import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url, downloaded_files):
    """
    Fetches an image from a URL and saves it into Fetched_Images folder.
    Prevents duplicates and respects network errors.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image with a User-Agent header
        headers = {"User-Agent": "UbuntuFetcher/1.0 (Respectful Bot)"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()  # Raise exception for HTTP errors

        # Check Content-Type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image, Content-Type={content_type})")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If no filename, create one from hash
            filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Check for duplicates
        if filename in downloaded_files:
            print(f"⏩ Skipped duplicate: {filename}")
            return
        downloaded_files.add(filename)

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ Unexpected error for {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask user for one or multiple URLs
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    downloaded_files = set()  # Track saved images to prevent duplicates

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url, downloaded_files)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
