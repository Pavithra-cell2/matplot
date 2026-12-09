import requests

# Base URL
BASE_URL = "https://jsonplaceholder.typicode.com"

# Requirement 1: GET first 5 users
print("----- GET USERS -----")

response = requests.get(
    f"{BASE_URL}/users",
    timeout=10
)

if response.status_code == 200:
    users = response.json()

    for user in users[:5]:
        print(
            user["id"],
            "-",
            user["name"],
            "-",
            user["email"]
        )

# Requirement 2: POST request
print("\n----- POST REQUEST -----")

new_post = {
    "title": "Python Learning",
    "body": "Learning REST API using Python",
    "userId": 1
}

response = requests.post(
    f"{BASE_URL}/posts",
    json=new_post,
    timeout=10
)

created_post = response.json()

print(
    "POST:",
    response.status_code,
    ", id:",
    created_post["id"]
)

# Requirement 3: PUT, PATCH, DELETE
print("\n----- UPDATE AND DELETE -----")

put_response = requests.put(
    f"{BASE_URL}/posts/1",
    json={
        "id": 1,
        "title": "Updated Title",
        "body": "Updated Body",
        "userId": 1
    },
    timeout=10
)

patch_response = requests.patch(
    f"{BASE_URL}/posts/1",
    json={"title": "Patched Title"},
    timeout=10
)

delete_response = requests.delete(
    f"{BASE_URL}/posts/1",
    timeout=10
)

print(
    "PUT:",
    put_response.status_code,
    "| PATCH:",
    patch_response.status_code,
    "| DELETE:",
    delete_response.status_code
)

# Requirement 4: GET invalid post
print("\n----- ERROR HANDLING -----")

response = requests.get(
    f"{BASE_URL}/posts/9999",
    timeout=10
)

if response.status_code == 404:
    print(
        "GET /posts/9999 ->",
        response.status_code,
        "Not found"
    )
else:
    print("Status code:", response.status_code)

# Requirement 5: Explain status codes
print("\n----- STATUS CODE EXPLANATION -----")

def explain_status(code):

    messages = {
        200: "Success - Request completed",
        201: "Created - Resource created successfully",
        400: "Bad Request - Invalid request",
        401: "Unauthorized - Authentication required",
        404: "Not Found - Resource not found",
        500: "Internal Server Error - Server problem"
    }

    return messages.get(code, "Unknown status code")


for code in [200, 201, 400, 401, 404, 500]:
    print(code, "-", explain_status(code))

