import json

# Load survey questions
with open("questions.json", "r") as file:
    questions = json.load(file)

responses = {}

for q in questions:
    answer = input(q["question"] + " ")
    responses[q["question"]] = answer

# Save responses
with open("responses.json", "w") as file:
    json.dump(responses, file, indent=4)

print("✅ Survey completed! Responses saved.")
