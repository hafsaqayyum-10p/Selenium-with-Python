import requests
from utils.config import Config

# Initialize a session to persist cookies (especially sid)
session = requests.Session()

# Set the base URL
BASE_URL = Config.BASE_URL

# Set the session cookie manually (or replace this with login logic if needed)
session.cookies.set("sid", Config.SID_COOKIE, domain=Config.BASE_URL)

# Common headers
headers = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

# --- POST: Mark user online ---
def test_post_mark_user_online():
    url = f"{BASE_URL}/core/markUserOnline"
    response = session.post(url, headers=headers)
    print("POST /markUserOnline:", response.status_code)
    print(response.text)


# --- GET: Example user profile or dashboard info ---
def test_get_user_profile():
    url = f"{BASE_URL}/core/userProfile"  # Replace with actual endpoint
    response = session.get(url, headers=headers)
    print("GET /userProfile:", response.status_code)
    try:
        print(response.json())
    except Exception:
        print(response.text)


# --- PUT: Example to update user profile ---
def test_put_update_user():
    url = f"{BASE_URL}/core/userProfile/update"  # Replace with actual endpoint
    payload = {
        "name": "Updated Name",
        "status": "Available"
    }
    response = session.put(url, json=payload, headers=headers)
    print("PUT /userProfile/update:", response.status_code)
    try:
        print(response.json())
    except Exception:
        print(response.text)


# --- DELETE: Example to logout or delete something ---
def test_delete_user_session():
    url = f"{BASE_URL}/core/logout"  # Replace with actual endpoint
    response = session.delete(url, headers=headers)
    print("DELETE /logout:", response.status_code)
    print(response.text)


# --- Run All Tests ---
if __name__ == "__main__":
    print("Running API Tests...\n")
    test_post_mark_user_online()
    print("\n--------------------------\n")
    test_get_user_profile()
    print("\n--------------------------\n")
    test_put_update_user()
    print("\n--------------------------\n")
    test_delete_user_session()