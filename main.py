import json
import os

# Get the directory where this script is located
base_dir = os.path.dirname(os.path.abspath(__file__))

# Build the full path to questions.json
questions_path = os.path.join(base_dir, "questions.json")

# Load survey questions
with open(questions_path, "r") as file:
    questions = json.load(file)

responses = {}

for q in questions:
    answer = input(q["question"] + " ")
    responses[q["question"]] = answer

# Save responses
responses_path = os.path.join(base_dir, "responses.json")
with open(responses_path, "w") as file:
    json.dump(responses, file, indent=4)

print("✅ Survey completed! Responses saved.")
