from app.services.gemini import generate_ai_response

response = generate_ai_response("Hello! Introduce yourself briefly.")

print("Gemini Response:")
print(response)