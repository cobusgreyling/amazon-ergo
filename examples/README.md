# Examples

Minimal clients for Amazon Ergo on Amazon Bedrock. They are starters, not a production SDK.

| File | API | Credentials |
| --- | --- | --- |
| [bedrock_converse.py](bedrock_converse.py) | Converse | Standard AWS credentials. Needs `bedrock:InvokeModel`. |
| [bedrock_chat.py](bedrock_chat.py) | OpenAI-compatible Chat Completions | `AWS_BEARER_TOKEN_BEDROCK` |

Both default to `global.amazon.ergo-1.0` in `us-west-2`. Change `MODEL_ID` to `us.amazon.ergo-1.0` for the US profile.

```bash
pip install -U boto3
python bedrock_converse.py
```

```bash
pip install -U openai
export AWS_BEARER_TOKEN_BEDROCK=...
python bedrock_chat.py
```

Do not call the base model id `amazon.ergo-1.0`. Bedrock rejects it for in-Region invocation.

Self-host examples belong with the engine you pick. Use the upstream recipes rather than a second copy that will go stale:

- <https://recipes.vllm.ai/Amazon-FMR/Ergo>
- <https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo>
