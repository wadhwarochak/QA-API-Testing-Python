
import requests

url = "https://restful-booker.herokuapp.com/booking"

response = requests.get(url)

print("Status Code:", response.status_code)
print("Response URL:", response.url)
print("Response Headers:", response.headers)
print("Response Text:", response.text[:200])
print("Response JSON:", response.json()[:3])
print("Response Time:", response.elapsed.total_seconds(), "seconds")
