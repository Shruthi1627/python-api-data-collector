import requests
import json

from models import Post
from pydantic import ValidationError

url = "https://jsonplaceholder.typicode.com/posts"
try:
    response = requests.get(url,timeout=5)
    response.raise_for_status()
    data = response.json()

    validated_posts = []
    for i in data[:5]:
        post = Post.model_validate(i) # Validate API data using the Post model
        # post = { 
        #     "id": i["id"],
        #     "userId": i["userId"],
        #     "title": i["title"]
        # }
        validated_posts.append(post)

        posts = [post.model_dump() for post in validated_posts]  # Convert Pydantic objects into dictionaries
except requests.exceptions.Timeout:
    print("API request timed out. Please try again.")
except requests.exceptions.HTTPError:
    print(f"HTTP error: {response.status_code}")
else:
    # print(posts[0])
    # print(len(posts))
    # print(response.status_code)

    with open("posts.json","w") as file:
        json.dump(posts,file)

    print(Post.model_json_schema())  # Generate JSON Schema -- shows the expected structure and data types
    print(validated_posts[0].model_dump_json()) #Generate JSON from a pydantic object -- Convert Validated Pydantic Object onto JSON String

    print("Posts saved successfully!")

# Pydantic Validation Test
# invalid_post = {
#     "id": 1,
#     "userId": "wrong",
#     "title": "Learning Pydantic"
# }
# try:
#     post = Post.model_validate(invalid_post)
#     print(post)
# except ValidationError as e:
#     print("Validation Error:",e)