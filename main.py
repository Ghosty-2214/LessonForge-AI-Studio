from gemini_client import generate_lesson
import gui 

print("\n=== EduAI Studio ===\n")

topic = input("Enter Topic: ")

print("\nGenerating lesson...\n")

result = generate_lesson(topic)

print(result)