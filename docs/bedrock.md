# Amazon Ergo on Amazon Bedrock

Amazon Ergo-1.0 is on Bedrock as a text model with a 1M context window and a 128K max output. In-Region inference is not supported. Every API call uses a cross-Region inference profile.

Official card: <https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html>

## Model ids

| Call this | Do not call this |
| --- | --- |
| `global.amazon.ergo-1.0` | `amazon.ergo-1.0` |
| `us.amazon.ergo-1.0` | |

A request that uses the base id returns HTTP 400: invocation of that model id in-Region is not supported.

- **Global** can route to a supported commercial Region worldwide. It is the cheaper list price.
- **US** routes among US Regions. The published geo table lists `us-east-2` as the destination for `us-east-1`, `us-east-2`, `us-west-1`, and `us-west-2`. Routing changes. Read it back with `GetInferenceProfile` from the source Region.

Source Regions for the US profile are N. Virginia, Ohio, N. California, and Oregon. Global is enabled from many other commercial Regions, including `af-south-1`, and is not enabled from every Region. The Bedrock card has the full table. Hong Kong, Bahrain, and the UAE and Saudi Arabia Regions were listed without Global at launch.

Endpoint host: `https://bedrock-runtime.<region>.amazonaws.com`

## Pricing

On-demand prices per 1 million tokens, from the Bedrock model card at launch. Standard, Flex, and Batch are the same rate. Confirm on <https://aws.amazon.com/bedrock/pricing/> before you budget a workload.

| Inference | Input | Output | Cache read | Cache write (30 min TTL) |
| --- | --- | --- | --- | --- |
| Global | $1.00 | $3.00 | $0.03 | $1.25 |
| US | $1.10 | $3.30 | $0.033 | $1.375 |

Amazon says standard Bedrock serving on Trainium3 exceeds 400 output tokens per second. Turbo mode on Trainium3SR reaches 2,200 and was in limited preview at launch, with pricing still to be announced.

On Bedrock, Ergo runs with zero data retention and zero operator access. Prompts and outputs are not used to train models. Amazon Bedrock Guardrails are supported. Knowledge Bases, intelligent prompt routing, CountTokens, and watermarking are not.

## Rules that surprise people

- Reasoning is always on. `reasoning_effort` of `none` returns 400. Allowed values documented by AWS include `low`, `medium`, `high`, `xhigh`, and `max`.
- Reserve at least **8,192** output tokens. Reasoning consumes part of that budget before the answer starts.
- The model is text only. Do not send images.
- Supported APIs on `bedrock-runtime`: Converse, InvokeModel, Chat Completions, and Responses.
- Supported Bedrock features include streaming, implicit and explicit prompt caching, client-side tool use, server-side web search, structured output, system prompts, invocation logs, Guardrails, summarized reasoning, batch, and application inference profiles.

## IAM

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream"
      ],
      "Resource": [
        "arn:aws:bedrock:*:*:inference-profile/us.amazon.ergo-1.0",
        "arn:aws:bedrock:*:*:inference-profile/global.amazon.ergo-1.0",
        "arn:aws:bedrock:*::foundation-model/amazon.ergo-1.0"
      ]
    }
  ]
}
```

For the OpenAI-compatible endpoint, create a long-term key in the Bedrock console and export it as `AWS_BEARER_TOKEN_BEDROCK`.

## Minimal Converse call

```python
import boto3

client = boto3.client("bedrock-runtime", region_name="us-west-2")
response = client.converse(
    modelId="global.amazon.ergo-1.0",  # or us.amazon.ergo-1.0
    messages=[
        {
            "role": "user",
            "content": [{"text": "Write a Python function that reverses a string."}],
        }
    ],
    inferenceConfig={"maxTokens": 8192},
)
print(response["output"]["message"]["content"][0]["text"])
```

## OpenAI-compatible call

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://bedrock-runtime.us-west-2.amazonaws.com/openai/v1",
    api_key=os.environ["AWS_BEARER_TOKEN_BEDROCK"],
)
resp = client.chat.completions.create(
    model="global.amazon.ergo-1.0",
    messages=[{"role": "user", "content": "Write a Python function that reverses a string."}],
    reasoning_effort="medium",
    max_completion_tokens=8192,
)
print(resp.choices[0].message.content)
```

Runnable copies live in [`examples/`](../examples).

## Coding tools

AWS documents Ergo with Claude Code (through a LiteLLM proxy), Codex, OpenCode, and Kiro. Follow their page rather than a copied config, because the proxy and tool schemas move:

<https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html>

OpenCode's documented shape points `baseURL` at `https://bedrock-runtime.us-west-2.amazonaws.com/openai/v1` and the model id at `global.amazon.ergo-1.0`. Use the context and output limits from the model card: 1,048,576 and 131,072.

## Customize

Fine-tune Ergo with your data on SageMaker AI, using Amazon's recipes or your own. A customized or self-hosted deployment is yours to evaluate. The Bedrock service card's guardrails do not automatically cover weights you run yourself.
