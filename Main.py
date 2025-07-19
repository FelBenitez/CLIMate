import ollama
import sys

# Get the message from command line arguments
if len(sys.argv) < 2:
    print("Usage: climate \"your message here\"")
    sys.exit(1)

# Grab message from 1st arg
user_message = sys.argv[1]

# Initialize the Ollama client
client = ollama.Client()

# Define the model and the input prompt
model = "llama3.1:8b-instruct-q4_K_M"  # Replace with your model name

# Send the query to the model
response = client.generate(model=model, prompt=user_message)

# Print the response
print(response.response)