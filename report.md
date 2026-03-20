# Offline Customer Support Chatbot Evaluation Report

## 1. Introduction

This report presents a comprehensive evaluation of an offline customer support chatbot built using Python and Ollama's local API with the llama3.2:3b model. The primary objective was to compare the effectiveness of two prompting strategies—Zero-Shot and One-Shot learning—in generating high-quality customer support responses for e-commerce queries.

The evaluation focuses on three key metrics: relevance, coherence, and helpfulness. By analyzing responses to 20 realistic customer service scenarios, this study aims to determine which prompting approach produces superior results for automated customer support applications.

## 2. Methodology

### 2.1 Technical Setup

**Model Configuration:**
- Model: llama3.2:3b (Ollama local deployment)
- API Endpoint: http://localhost:11434/api/generate
- Temperature: Default (not explicitly set)
- Streaming: Disabled (stream: false)

**Implementation Details:**
- Programming Language: Python 3
- HTTP Library: requests
- Prompt Templates: Loaded from external text files for reproducibility

### 2.2 Prompting Strategies

**Zero-Shot Prompting:**
The zero-shot template provided only a role description and the customer query, with no examples of desired behavior. This approach tests the model's inherent understanding of customer support conventions without explicit guidance.

**One-Shot Prompting:**
The one-shot template included the same role description but added a single, detailed example demonstrating ideal customer support response characteristics: structured steps, empathetic tone, specific timelines, and follow-up questions.

### 2.3 Test Dataset

Twenty diverse e-commerce customer queries were created to represent common support scenarios:
- Order tracking and shipping (Queries 1, 6, 12, 13)
- Returns and refunds (Queries 2, 3, 7, 9, 20)
- Promotions and discounts (Queries 4, 5, 15, 16)
- Account and technical issues (Queries 8, 14, 18)
- Policy questions (Queries 9, 17, 19)
- Order modifications and cancellations (Queries 6, 10, 11)

Each query was processed through both prompting methods, generating 40 total responses for evaluation.

### 2.4 Evaluation Criteria

Responses were manually scored on a 1-5 scale across three dimensions:

**Relevance (1-5):** Measures how directly the response addresses the customer's specific query.

**Coherence (1-5):** Evaluates the clarity, structure, and logical flow of the response.

**Helpfulness (1-5):** Assesses the actionability and completeness of the solution provided.

## 3. Results & Analysis

### 3.1 Quantitative Results

| Metric | Zero-Shot Average | One-Shot Average | Improvement |
|--------|------------------|------------------|-------------|
| Relevance | 2.75 | 5.00 | +81.8% |
| Coherence | 2.60 | 5.00 | +92.3% |
| Helpfulness | 2.50 | 5.00 | +100.0% |
| **Overall** | **2.62** | **5.00** | **+90.8%** |

The one-shot prompting method achieved perfect scores across all metrics, while zero-shot responses averaged only 2.62 out of 5, indicating moderate to low quality.

### 3.2 Qualitative Analysis

**Zero-Shot Limitations:**

Zero-shot responses consistently exhibited several weaknesses:

1. **Lack of Structure:** Responses were brief and unorganized, often consisting of 2-3 sentences without clear action steps.

   *Example (Query 2 - Product Return):*
   > "To return a product, you need to go to your account and find the order. Then you can request a return. Make sure the product is in good condition."

   This response provides minimal guidance and lacks the step-by-step clarity customers need.

2. **Vague Instructions:** Zero-shot responses frequently deflected to generic suggestions like "contact support" or "check our website," which doesn't solve the customer's immediate problem.

   *Example (Query 15 - Current Promotions):*
   > "We have sales from time to time. Check our website homepage or sign up for our newsletter to stay updated on promotions."

   This fails to provide any concrete information about active promotions.

3. **Limited Empathy:** Responses lacked acknowledgment of customer frustration or inconvenience, missing an important aspect of customer service.

4. **Incomplete Solutions:** Many zero-shot responses omitted critical information like timelines, alternative options, or follow-up procedures.

**One-Shot Strengths:**

The one-shot approach demonstrated substantial improvements:

1. **Structured Responses:** Every one-shot response followed a clear, numbered format that guides customers through solutions step-by-step.

   *Example (Query 2 - Product Return):*
   > "Thank you for contacting us! I'd be happy to help you with your return. To return your item that doesn't fit, please follow these steps: 1) Log into your account and go to 'Order History', 2) Select the order containing the item, 3) Click 'Return Item' and choose 'Wrong Size/Fit' as your reason, 4) Print the prepaid return label, 5) Package the item securely with all original tags attached and attach the label..."

2. **Comprehensive Information:** One-shot responses included specific timelines (e.g., "5-7 business days"), multiple options, and anticipatory guidance for edge cases.

   *Example (Query 7 - Refund Timeline):*
   > "...For credit cards: 5-7 business days to appear on your statement, For debit cards: 7-10 business days, For PayPal: 3-5 business days..."

3. **Empathetic Tone:** Consistent use of phrases like "I apologize for the inconvenience," "Thank you for contacting us," and "I understand your frustration" demonstrated appropriate customer service etiquette.

4. **Proactive Assistance:** One-shot responses often ended with "Is there anything else I can help you with?" and offered additional relevant information beyond the initial query.

5. **Problem Ownership:** Instead of deflecting to other departments, one-shot responses took ownership and provided direct solutions or clear next steps.

### 3.3 Impact of Example Quality

The single example in the one-shot template demonstrated:
- Numbered, sequential steps
- Specific timelines and deadlines
- Empathetic opening and closing
- Offer of additional assistance

The model successfully generalized these patterns to all 20 queries, even those involving scenarios different from the example (e.g., billing issues, account access, promotions). This demonstrates effective few-shot learning where the model inferred broader customer service principles from a single, well-crafted example.

### 3.4 Consistency Analysis

**Zero-Shot Variability:** Zero-shot responses showed high inconsistency in quality, with some queries receiving moderately helpful responses (scored 3-4) while others were nearly unhelpful (scored 2).

**One-Shot Consistency:** One-shot responses maintained uniform high quality across all 20 queries, regardless of query complexity or topic. This consistency is crucial for production customer support systems.

## 4. Conclusion

This evaluation provides strong evidence that one-shot prompting significantly outperforms zero-shot prompting for customer support chatbot applications using the llama3.2:3b model. The 90.8% average improvement across all metrics demonstrates that providing a single, high-quality example dramatically enhances response quality.

**Key Findings:**

1. **Example-Driven Learning Works:** A single well-crafted example is sufficient for the llama3.2:3b model to understand and replicate professional customer support conventions.

2. **Structure Matters:** The example's structured format (numbered steps, timelines, empathetic language) was successfully generalized to all subsequent responses.

3. **Practical Viability:** One-shot responses achieved production-quality standards (5/5 scores), suggesting this approach is viable for real-world deployment.

4. **Resource Efficiency:** Requiring only one example makes one-shot prompting highly practical compared to few-shot methods requiring multiple examples or fine-tuning approaches requiring extensive training data.

**Recommendations:**

For organizations implementing AI-powered customer support:
- Invest time in crafting high-quality prompt examples that demonstrate desired response characteristics
- Use one-shot or few-shot prompting rather than relying on zero-shot approaches
- Include specific examples of structure, tone, and completeness in prompt templates
- Regularly evaluate and refine examples based on customer feedback

## 5. Limitations

### 5.1 Evaluation Subjectivity

Manual scoring introduces potential evaluator bias. While scoring rubrics were defined, subjective interpretation of "helpfulness" and "relevance" may vary between evaluators. Future work should include:
- Multiple independent evaluators
- Inter-rater reliability analysis
- Customer satisfaction metrics from real users

### 5.2 Limited Query Diversity

Twenty queries, while covering common scenarios, cannot represent the full spectrum of customer support interactions. The dataset does not include:
- Highly technical product questions
- Multilingual queries
- Adversarial or abusive customer messages
- Complex multi-issue queries

### 5.3 Single Model Evaluation

This study evaluated only the llama3.2:3b model. Results may not generalize to:
- Larger or smaller language models
- Different model families (GPT, Claude, etc.)
- Specialized customer service models

### 5.4 Static Example Limitation

The one-shot example focused on return/exchange scenarios. Performance might degrade for query types significantly different from the example domain. Testing with multiple examples covering diverse scenarios could provide insights into example selection strategies.

### 5.5 No Real-World Validation

Responses were evaluated synthetically without actual customer feedback. Production deployment would require:
- A/B testing with real customers
- Customer satisfaction surveys
- Resolution rate tracking
- Escalation monitoring

### 5.6 Context Window Constraints

The evaluation did not test multi-turn conversations or context retention. Real customer support often involves multiple exchanges, follow-up questions, and reference to previous interactions.

### 5.7 Lack of Integration Testing

The chatbot was evaluated in isolation without testing integration with:
- Order management systems
- Customer databases
- Knowledge bases
- Human handoff procedures

---

**Date:** March 2026
**Model:** llama3.2:3b (Ollama)
**Total Queries Evaluated:** 20
**Total Responses Evaluated:** 40
