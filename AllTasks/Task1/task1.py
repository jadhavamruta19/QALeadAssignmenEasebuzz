import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"
POSTS_ENDPOINT = "/posts"
OUTPUT_FILE = "first_5_posts.json"


def get_posts():
    """Send GET request to fetch all posts"""
    try:
        response = requests.get(BASE_URL + POSTS_ENDPOINT, timeout=5)
        assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
        #print(json.dumps(response.json(), indent=4))
        print(f"Total Record count:{len(response.json())}")
        return response.json()
    except requests.exceptions.RequestException as error:
        print(f"API request failed with error: {error}")
        return None


def validate_post_schema(posts):
    """Validate required keys in each post"""
    required_keys = {"userId", "id", "title", "body"}
    for post in posts:
        if not required_keys.issubset(post.keys()):
            raise ValueError(f"Schema validation failed for post: {post}")

    print("Response contains required keys")


def save_first_five_posts(posts):
    """Save first 5 posts to a JSON file"""
    first_five = posts[:5]

    with open(OUTPUT_FILE, "w") as file:
        json.dump(first_five, file, indent=4)

    print(f"First 5 posts saved to {OUTPUT_FILE}")


def main():
    print("Starting API automation script...\n")

    posts = get_posts()
    if posts:
        validate_post_schema(posts)
        save_first_five_posts(posts)

    print("\nScript execution done!.")


if __name__ == "__main__":
    main()