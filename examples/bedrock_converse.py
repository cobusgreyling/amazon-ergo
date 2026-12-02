"""Call Amazon Ergo on Bedrock with the Converse API.

Uses the Global cross-Region profile. Swap the model id for
``us.amazon.ergo-1.0`` when processing must stay in the United States.

Auth is the standard AWS credential chain (environment, profile, or role).
The caller needs bedrock:InvokeModel on the inference profile.
"""

import boto3

REGION = "us-west-2"
MODEL_ID = "global.amazon.ergo-1.0"


def main() -> None:
    client = boto3.client("bedrock-runtime", region_name=REGION)
    response = client.converse(
        modelId=MODEL_ID,
        system=[{"text": "You are a careful coding assistant. Prefer short answers."}],
        messages=[
            {
                "role": "user",
                "content": [
                    {"text": "Write a Python function that reverses a string, plus a one-line test."}
                ],
            }
        ],
        inferenceConfig={"maxTokens": 8192, "temperature": 0.2},
    )
    for block in response["output"]["message"]["content"]:
        if "text" in block:
            print(block["text"])
    usage = response.get("usage", {})
    print(
        f"\ninput={usage.get('inputTokens')} output={usage.get('outputTokens')}"
    )


if __name__ == "__main__":
    main()
