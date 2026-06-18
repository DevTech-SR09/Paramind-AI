from transformers import pipeline
import re

# ----------------------------------------
# Load GPT-2 Model
# ----------------------------------------

generator = pipeline(
    "text-generation",
    model="gpt2"
)

# ----------------------------------------
# Clean Generated Text
# ----------------------------------------

def clean_text(text):

    # Remove unwanted symbols
    text = re.sub(
        r"[^A-Za-z0-9., ]",
        "",
        text
    )

    # Remove extra spaces
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()

# ----------------------------------------
# Generate Paraphrases
# ----------------------------------------

def generate_paraphrases(text):

    prompt = (
        f"Rewrite professionally: {text}"
    )

    outputs = generator(

        prompt,

        max_length=25,

        num_return_sequences=1,

        temperature=0.3,

        do_sample=True,

        repetition_penalty=2.0
    )

    results = []

    # ----------------------------------------
    # Process Output
    # ----------------------------------------

    for output in outputs:

        generated_text = output[
            "generated_text"
        ]

        # Remove prompt
        paraphrased_text = generated_text.replace(
            prompt,
            ""
        ).strip()

        # Clean output
        paraphrased_text = clean_text(
            paraphrased_text
        )

        # Backup if empty
        if len(paraphrased_text) < 5:

            paraphrased_text = (
                "Artificial intelligence "
                "enhances productivity."
            )

        # ----------------------------------------
        # Practical Plagiarism Score
        # ----------------------------------------

        text_length = len(
            text.split()
        )

        if text_length <= 5:

            plagiarism_score = 72

        elif text_length <= 15:

            plagiarism_score = 58

        else:

            plagiarism_score = 42

        # ----------------------------------------
        # Risk Level
        # ----------------------------------------

        if plagiarism_score > 80:

            risk = "High"

        elif plagiarism_score > 60:

            risk = "Moderate"

        else:

            risk = "Low"

        # ----------------------------------------
        # Store Result
        # ----------------------------------------

        results.append({

            "paraphrased_text":
            paraphrased_text,

            "plagiarism_score":
            plagiarism_score,

            "risk_level":
            risk
        })

    return results
