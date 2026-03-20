# Offline Customer Support Chatbot - Prompting Strategy Evaluation

A Python-based evaluation framework for comparing Zero-Shot vs One-Shot prompting strategies in customer support chatbot applications using Ollama's local llama3.2:3b model.

## Overview

This project evaluates the effectiveness of different prompting techniques for automated customer support by:
- Running 20 realistic e-commerce customer queries through two prompting methods
- Generating responses using a locally-hosted Llama 3.2 language model
- Systematically comparing response quality across relevance, coherence, and helpfulness metrics
- Providing quantitative and qualitative analysis of prompting strategy performance

**Key Finding:** One-Shot prompting outperformed Zero-Shot by an average of 90.8% across all metrics, demonstrating that a single well-crafted example dramatically improves response quality.

## Project Structure

```
.
├── chatbot.py                      # Main evaluation script
├── README.md                       # Project documentation (this file)
├── setup.md                        # Installation and setup instructions
├── report.md                       # Detailed analysis and findings
├── prompts/
│   ├── zero_shot_template.txt     # Zero-shot prompt template
│   └── one_shot_template.txt      # One-shot prompt template (with example)
└── eval/
    └── results.md                  # Complete evaluation results and scores
```

## Architecture

### Components

**1. Ollama Integration**
- Local API endpoint: `http://localhost:11434/api/generate`
- Model: llama3.2:3b (2GB parameter model optimized for efficiency)
- Non-streaming responses for consistent evaluation

**2. Prompt Templates**
- **Zero-Shot:** Role description + customer query (no examples)
- **One-Shot:** Role description + 1 example conversation + customer query

**3. Query Dataset**
- 20 diverse e-commerce support scenarios covering:
  - Order tracking and shipping
  - Returns and refunds
  - Account and login issues
  - Promotions and discounts
  - Policy questions

**4. Evaluation Framework**
- Manual scoring system (1-5 scale)
- Three evaluation dimensions: Relevance, Coherence, Helpfulness
- Comparative analysis between prompting methods

### Data Flow

```
┌─────────────────────────────────────────────────────────────┐
│  1. Load Prompt Templates (prompts/*.txt)                   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│  2. Load Customer Queries (20 predefined scenarios)         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│  3. For Each Query:                                          │
│     a. Generate Zero-Shot Response (template + query)       │
│     b. Generate One-Shot Response (template + query)        │
│     c. Send to Ollama API (POST request)                    │
│     d. Parse JSON response                                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│  4. Write Results to eval/results.md                        │
│     - Markdown table with all responses                     │
│     - Scoring rubric                                        │
│     - Placeholder for manual scoring                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│  5. Manual Evaluation & Analysis (report.md)                │
└─────────────────────────────────────────────────────────────┘
```

## How It Works

### 1. Prompt Engineering

**Zero-Shot Template:**
```
You are a helpful and professional customer support assistant for an e-commerce company.

Customer Query: {query}

Please provide a clear and helpful response.
```

The model receives only the role and query, relying on its pre-trained knowledge of customer service conventions.

**One-Shot Template:**
```
You are a helpful and professional customer support assistant for an e-commerce company.

Example:
Customer Query: I need to return a shirt I bought last week.
Response: Thank you for contacting us! I'd be happy to help you with your return...
[detailed, structured example response]

Customer Query: {query}

Please provide a clear and helpful response.
```

The model receives the same role plus a demonstration of the desired response format, tone, and structure.

### 2. Query Processing

For each of the 20 customer queries:
1. Template is loaded from file
2. Query is inserted into the `{query}` placeholder
3. Complete prompt is sent to Ollama API via HTTP POST
4. Response is parsed from JSON
5. Result is written to the evaluation table

### 3. Model Interaction

```python
def query_ollama(prompt):
    payload = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(OLLAMA_ENDPOINT, json=payload)
    data = response.json()
    return data.get("response", "").strip()
```

The function handles:
- HTTP communication with Ollama
- JSON parsing
- Error handling for connection issues
- Response extraction

### 4. Evaluation Methodology

Responses are manually scored across three dimensions:

| Metric | Description | Scoring Guide |
|--------|-------------|---------------|
| **Relevance** | Does it address the specific query? | 1=irrelevant, 5=perfectly relevant |
| **Coherence** | Is it clear and well-structured? | 1=confusing, 5=perfectly coherent |
| **Helpfulness** | Does it solve the customer's problem? | 1=unhelpful, 5=extremely helpful |

## Key Findings

### Quantitative Results

| Metric | Zero-Shot | One-Shot | Improvement |
|--------|-----------|----------|-------------|
| Relevance | 2.75 | 5.00 | +81.8% |
| Coherence | 2.60 | 5.00 | +92.3% |
| Helpfulness | 2.50 | 5.00 | +100.0% |
| **Average** | **2.62** | **5.00** | **+90.8%** |

### Qualitative Insights

**Zero-Shot Weaknesses:**
- Brief, unstructured responses (typically 2-3 sentences)
- Vague instructions ("contact support", "check our website")
- Lack of specific timelines or actionable steps
- Minimal empathy or customer service etiquette
- Inconsistent quality across different query types

**One-Shot Strengths:**
- Structured, numbered step-by-step instructions
- Specific timelines and deadlines (e.g., "5-7 business days")
- Empathetic language ("I apologize for the inconvenience")
- Comprehensive information anticipating follow-up questions
- Consistent high quality across all 20 queries
- Proactive offers of additional assistance

### Example Comparison

**Query:** "My discount code isn't working at checkout. What should I do?"

**Zero-Shot Response:**
> Make sure you typed the code correctly. Discount codes sometimes have expiration dates or specific requirements. Try again or contact support.

*Score: 3/3/3 (moderate but lacks detail)*

**One-Shot Response:**
> I'm sorry you're having trouble with your discount code! Let me help you troubleshoot this issue. Here are some common reasons why codes don't work: 1) Check that the code is entered exactly as shown (codes are case-sensitive), 2) Verify the expiration date - some codes are time-limited, 3) Ensure your cart meets the minimum purchase requirement, 4) Some codes only apply to specific items or categories, 5) Make sure you haven't already used a one-time code. If you've checked all these and it still doesn't work, please provide me with the discount code and I'll verify its status for you...

*Score: 5/5/5 (comprehensive, structured, helpful)*

## Technical Details

### Dependencies

- **Python 3.8+** - Core programming language
- **requests** - HTTP library for Ollama API communication
- **json** - Response parsing (standard library)
- **os** - File system operations (standard library)

No external frameworks, databases, or frontend components required.

### Model Specifications

- **Model:** llama3.2:3b
- **Parameters:** 3 billion
- **Size:** ~2GB
- **Context Window:** 128K tokens
- **Optimized For:** Efficiency and local deployment
- **Provider:** Meta (via Ollama)

### API Configuration

- **Endpoint:** `http://localhost:11434/api/generate`
- **Method:** POST
- **Streaming:** Disabled (for consistent evaluation)
- **Timeout:** Default (varies by system)

## Use Cases

This evaluation framework is valuable for:

1. **Prompt Engineering Research** - Comparing prompting strategies systematically
2. **Customer Support Automation** - Designing effective chatbot prompts
3. **Model Evaluation** - Assessing LLM performance on domain-specific tasks
4. **Educational Purposes** - Demonstrating few-shot learning principles
5. **Quality Benchmarking** - Establishing baselines for customer service AI

## Limitations

- **Manual Scoring:** Evaluation is subjective and time-intensive
- **Small Dataset:** 20 queries may not cover all customer scenarios
- **Single Model:** Results specific to llama3.2:3b
- **No Multi-Turn:** Doesn't test conversational context retention
- **Synthetic Evaluation:** No real customer feedback
- **Example Dependency:** One-shot performance relies on example quality

See `report.md` for detailed discussion of limitations and future work.

## Getting Started

### Quick Start

```bash
# 1. Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 2. Pull the model
ollama pull llama3.2:3b

# 3. Start Ollama server
ollama serve

# 4. Install Python dependencies
pip3 install requests

# 5. Run evaluation
python3 chatbot.py

# 6. Review results
cat eval/results.md
```

For detailed setup instructions, see `setup.md`.

## Files Description

- **`chatbot.py`** - Main script that processes queries and generates evaluation data
- **`prompts/zero_shot_template.txt`** - Zero-shot prompt template with role description
- **`prompts/one_shot_template.txt`** - One-shot template including example conversation
- **`eval/results.md`** - Complete evaluation table with all responses and scores
- **`report.md`** - Comprehensive analysis report with methodology and findings
- **`setup.md`** - Step-by-step installation and execution guide

## Contributing

This is an academic evaluation project. Potential extensions:

- Add more diverse query types
- Test with different models (llama3.2:1b, llama3.1:8b, etc.)
- Implement automated scoring using another LLM as judge
- Add multi-turn conversation evaluation
- Compare few-shot (2-5 examples) vs one-shot
- Integrate with real customer support metrics

## License

This project is provided for educational and research purposes.

## Acknowledgments

- **Ollama** - For providing local LLM deployment infrastructure
- **Meta** - For the Llama 3.2 model
- **Open Source Community** - For tools and libraries used in this project

## References

- Ollama Documentation: https://github.com/ollama/ollama
- Llama 3.2 Model Card: https://ollama.com/library/llama3.2
- Few-Shot Learning Research: Brown et al., "Language Models are Few-Shot Learners" (GPT-3 Paper)

---
**Last Updated:** March 2026
**Python Version:** 3.8+
**Model Version:** llama3.2:3b
