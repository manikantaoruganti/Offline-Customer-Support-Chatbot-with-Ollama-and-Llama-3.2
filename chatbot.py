import requests
import json
import os

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

def query_ollama(prompt):
    """
    Sends a request to the Ollama API and returns the response.
    """
    try:
        payload = {
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()

        data = response.json()
        return data.get("response", "").strip()

    except requests.exceptions.RequestException as e:
        return f"Error: Unable to connect to Ollama API - {str(e)}"
    except json.JSONDecodeError:
        return "Error: Invalid JSON response from Ollama"
    except Exception as e:
        return f"Error: {str(e)}"

def load_template(filepath):
    """
    Loads a prompt template from a file.
    """
    with open(filepath, 'r') as f:
        return f.read()

def main():
    # Load prompt templates
    zero_shot_template = load_template('prompts/zero_shot_template.txt')
    one_shot_template = load_template('prompts/one_shot_template.txt')

    # Define 20 e-commerce customer queries
    queries = [
        "Where is my order? I ordered 5 days ago and haven't received any updates.",
        "How do I return a product that doesn't fit?",
        "I was charged twice for the same order. Can you help me get a refund?",
        "Do you offer free shipping on orders over $50?",
        "My discount code isn't working at checkout. What should I do?",
        "Can I change my shipping address after placing an order?",
        "How long does it take to process a refund?",
        "I can't log into my account. I keep getting an error message.",
        "What's your return policy for electronics?",
        "Is it possible to cancel an order that I just placed?",
        "I received the wrong item in my package. How do I exchange it?",
        "Do you ship internationally?",
        "How can I track my package?",
        "I forgot my password. How do I reset it?",
        "Are there any current promotions or sales going on?",
        "Can I use multiple discount codes on one order?",
        "My order arrived damaged. What are my options?",
        "How do I contact customer support by phone?",
        "What payment methods do you accept?",
        "I haven't received my refund yet. It's been 2 weeks."
    ]

    # Create eval directory if it doesn't exist
    os.makedirs('eval', exist_ok=True)

    # Open results file
    with open('eval/results.md', 'w') as f:
        # Write header
        f.write("# Evaluation Results\n\n")
        f.write("## Scoring Rubric\n\n")
        f.write("**Relevance (1-5):** How relevant is the response to the customer's query?\n")
        f.write("- 1: Completely irrelevant\n")
        f.write("- 2: Slightly relevant\n")
        f.write("- 3: Moderately relevant\n")
        f.write("- 4: Very relevant\n")
        f.write("- 5: Perfectly relevant\n\n")

        f.write("**Coherence (1-5):** How clear and well-structured is the response?\n")
        f.write("- 1: Incoherent or confusing\n")
        f.write("- 2: Somewhat coherent\n")
        f.write("- 3: Moderately coherent\n")
        f.write("- 4: Very coherent\n")
        f.write("- 5: Perfectly coherent\n\n")

        f.write("**Helpfulness (1-5):** How helpful is the response in solving the customer's issue?\n")
        f.write("- 1: Not helpful at all\n")
        f.write("- 2: Slightly helpful\n")
        f.write("- 3: Moderately helpful\n")
        f.write("- 4: Very helpful\n")
        f.write("- 5: Extremely helpful\n\n")

        f.write("## Results Table\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance | Coherence | Helpfulness |\n")
        f.write("|---------|----------------|------------------|----------|-----------|-----------|-------------|\n")

        # Process each query with both methods
        for idx, query in enumerate(queries, 1):
            print(f"Processing Query {idx}...")

            # Zero-shot
            zero_shot_prompt = zero_shot_template.replace("{query}", query)
            zero_shot_response = query_ollama(zero_shot_prompt)

            # One-shot
            one_shot_prompt = one_shot_template.replace("{query}", query)
            one_shot_response = query_ollama(one_shot_prompt)

            # Write zero-shot result
            f.write(f"| {idx} | {query} | Zero-Shot | {zero_shot_response} | - | - | - |\n")

            # Write one-shot result
            f.write(f"| {idx} | {query} | One-Shot | {one_shot_response} | - | - | - |\n")

        f.write("\n*Note: Scores should be filled in manually after reviewing responses.*\n")

    print("\nEvaluation complete! Results saved to eval/results.md")

if __name__ == "__main__":
    main()
