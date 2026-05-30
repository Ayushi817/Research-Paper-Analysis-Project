


def generate_detailed_summary(input_text, llm_model):
    """
    Generate a detailed, well-structured summary
    using a Groq/OpenAI compatible LLM.
    """

    # Prompt for the LLM
    prompt = f"""
You are an expert research analyst and technical writer.

Your task is to carefully read the following text and generate
a comprehensive, structured summary that covers all key ideas,
concepts, and insights.

Instructions:

1. Provide a structured summary including:
   - Main idea or theme
   - Important subtopics
   - Key findings or arguments
   - Examples or important details

2. Explain complex concepts in simple terms.

3. Ensure clarity and depth.

4. Present the output using:
   - Headings
   - Bullet points
   - Short paragraphs

5. If the text is technical, include:
   "Explanation in Simple Terms"

Input Text:
{input_text}

Output Format:
- Title / Theme
- Summary
- Key Points
- Explanation in Simple Terms
"""

    # Invoke the LLM
    response = llm_model.invoke(prompt)

    # Safely extract response text
    if isinstance(response, str):
        return response.strip()

    elif hasattr(response, "content"):
        return response.content.strip()

    elif hasattr(response, "text"):
        return response.text.strip()

    else:
        return str(response).strip()