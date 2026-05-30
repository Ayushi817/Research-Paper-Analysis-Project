import json
from typing import List, Dict


def refine_sections(input_list: str, llm) -> List[Dict]:

    prompt = f"""
You are a precise data processor.

I will give you a JSON list of sections from a research paper.
Each item may have:
- "section" (string)
- optional "subsection" (string)
- "start" (integer)

Some entries are unnecessary and must be removed completely:

1. Figure or Table captions
   (anything starting with "Figure" or "Table")

2. Incomplete or meaningless fragments
   (examples: "making", "length is smaller...", etc.)

3. Any noisy or irrelevant entries that are not proper sections.

Your task is to refine this list.

Rules:
- Keep only meaningful main sections and subsections.
- Main sections format:
  {{"section": "Section Name", "start": number}}

- Subsections format:
  {{
      "section": "Parent Section",
      "subsection": "Subsection Name",
      "start": number
  }}

- Output MUST be strictly valid JSON.
- Return ONLY a JSON array.
- No explanation.
- No markdown.
- No extra text.

Here is the input JSON:

{input_list}

Always return list of dictionaries only.
"""

    try:
        # Call LLM
        assistant_text = llm.invoke(prompt).content.strip()

        # Convert string -> Python object
        sections = json.loads(assistant_text)

    except (json.JSONDecodeError, KeyError, TypeError) as e:

        print("Warning: LLM output not valid JSON.")
        print("Error:", e)
        sections = []

    return sections


def split_sections_with_content(
    text: str,
    detected_sections: List[Dict]
) -> Dict:
    """
    Split full paper text into sections/subsections
    using detected start positions.

    Returns:
        {
            "Introduction": "...content...",
            "3.1 Dataset": "...content..."
        }
    """

    # If no sections found
    if not detected_sections:
        return {
            "Full_Paper": text
        }

    # Sort by start index
    detected_sections = sorted(
        detected_sections,
        key=lambda x: x["start"]
    )

    results = {}

    for i, sec in enumerate(detected_sections):

        # Current section start
        start = sec["start"]

        # Next section start OR end of document
        end = (
            detected_sections[i + 1]["start"]
            if i + 1 < len(detected_sections)
            else len(text)
        )

        # Extract metadata
        section_name = sec["section"]
        subsection_name = sec.get("subsection", None)

        # Extract section content
        section_text = text[start:end].strip()

        # Store content
        results[section_name] = section_text

        # If subsection exists,
        # replace parent key with subsection key
        if subsection_name:

            results[subsection_name] = results.pop(section_name)

    return results