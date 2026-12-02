"""Call Amazon Ergo through Bedrock's OpenAI-compatible endpoint.

Create a long-term Bedrock API key and export it before running:

    export AWS_BEARER_TOKEN_BEDROCK=...

Reasoning is always on. ``reasoning_effort="none"`` returns HTTP 400.
Keep max_completion_tokens at 8192 or more so the reply has room after
the reasoning trace.
"""

import os

from openai import OpenAI

REGION = "us-west-2"
MODEL_ID = "global.amazon.ergo-1.0"


def main() -> None:
    client = OpenAI(
        base_url=f"https://bedrock-runtime.{REGION}.amazonaws.com/openai/v1",
        api_key=os.environ["AWS_BEARER_TOKEN_BEDROCK"],
    )
    response = client.chat.completions.create(
        model=MODEL_ID,
        messages=[
            {"role": "system", "content": "You are a careful coding assistant."},
            {
                "role": "user",
                "content": "Write a Python function that reverses a string, plus a one-line test.",
            },
        ],
        reasoning_effort="medium",
        max_completion_tokens=8192,
    )
    print(response.choices[0].message.content)
    print(response.usage)


if __name__ == "__main__":
    main()
