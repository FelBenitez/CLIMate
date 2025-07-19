import ollama

# Initialize the Ollama client
client = ollama.Client()

# Define the model and the input prompt
model = "llama3.1:8b-instruct-q4_K_M"  # Replace with your model name
prompt = "What is a terminal?"

# Send the query to the model
response = client.generate(model=model, prompt=prompt)

# Print the response
print(response.response)