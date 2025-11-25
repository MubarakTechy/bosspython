import requests

def check_website_connectivity(url):
    """
    Checks if a website URL is reachable and returns its status.
    """
    if not url.strip():
        print("Error: URL cannot be empty.")
        return

    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"Website {url} is up (Status Code: {response.status_code})")
        else:
            print(f"Website {url} returned a non-200 status code: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print(f"Website {url} is down (Connection Error)")
    except requests.exceptions.Timeout:
        print(f"Website {url} timed out (Timeout Error)")
    except requests.exceptions.MissingSchema:
        print(f"Invalid URL format: {url}. Include http:// or https://.")
    except requests.exceptions.RequestException as e:
        # Generic handler for other potential issues
        print(f"An error occurred while checking {url}: {e}")

# Get user input for the URL
url = input("Enter the website URL to check connectivity: ")

# Check the user-provided URL
check_website_connectivity(url)

# Example usages included in the original prompt
check_website_connectivity("")
check_website_connectivity("")
check_website_connectivity("google")
