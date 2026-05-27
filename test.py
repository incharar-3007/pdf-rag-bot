from google import genai

client = genai.Client(api_key="AIzaSyDbBQPQ0WswK6ba7bo4TDyt7-pZHGqilNw")

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Say hello"
)

print(response.text)