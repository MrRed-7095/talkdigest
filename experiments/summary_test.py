
"""Summarize a transcript with the OpenAI API using Structured Outputs.

Usage:
    python summary_test.py <transcript.txt>

Example:
    python summary_test.py ..\\..\\audio\\talk.small.txt

Needs OPENAI_API_KEY and OPENAI_MODEL in a .env file next to this script.
"""

import os
import sys
import textwrap
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError
from pydantic import BaseModel, Field

class TalkSummary(BaseModel):
    """The exact JSON shape we want back from the model."""

    summary: str = Field(description="A neutral summary of the talk in 3 to 5 sentences.")
    keywords: list[str] = Field(description="5 to 8 short keywords or keyphrases.")

INSTRUCTIONS = (
    "You summarize transcripts of conference talks."
    "The transcript was produced by automatic speech recognition and may contain small errors."
    "Write a neutral summary of 3 to 5 sentences in English and 5 to 8 keywords."
    "Use only information that is in the transcript."
)

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python summary_test.py <transcript.txt>")
        sys.exit(1)

    transcript_path = Path(sys.argv[1])
    if not transcript_path.is_file():
        print(f"File not found: {transcript_path}")
        sys.exit(1)

    # Load OPENAI_API_KEY and OPENAI_MODEL from .env into environment variables
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL")
    if not api_key or not model:
        print("Set OPENAI_API_KEY and OPENAI_MODEL in the .env file.")
        sys.exit(1)

    transcript = transcript_path.read_text(encoding="utf-8")
    print(f"Model: {model} | Transcript: {len(transcript.split())} words\n")

    client = OpenAI(api_key=api_key, timeout=60.0, max_retries=2)

    start = time.perf_counter()
    try:
        response = client.responses.parse(
            model=model,
            instructions=INSTRUCTIONS,
            input=transcript,
            text_format=TalkSummary,
        )
    except OpenAIError as error:
        print(f"OpenAI error: {type(error).__name__}: {error}")
        sys.exit(1)
    elapsed = time.perf_counter() - start

    result = response.output_parsed
    if result is None:
        print("The model returned no structured output (it may have refused).")
        sys.exit(1)

    print("Summary:")
    print(textwrap.fill(result.summary, width=90, initial_indent="  ", subsequent_indent="  "))
    print("\nKeywords:")
    print("  " + ", ".join(result.keywords))

    usage = response.usage
    print(
        f"\nTime: {elapsed:.1f}s | Tokens: {usage.input_tokens} in, "
        f"{usage.output_tokens} out, {usage.total_tokens} total"
    )


if __name__ == "__main__":
    main()