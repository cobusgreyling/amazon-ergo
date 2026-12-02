# Amazon Ergo

**Amazon Ergo is a 1.1 trillion parameter open-weights model for agentic coding and long-running professional work.** Amazon Frontier Model Research released it on 1 December 2026. You can download the weights today, or call Ergo on Amazon Bedrock.

This is an unofficial community guide. It is not affiliated with Amazon, AWS, or Amazon Frontier Model Research, and it does not host the weights.

[Download the weights](docs/download.md) · [Call it on Bedrock](docs/bedrock.md) · [Self-host](docs/self-host.md) · [Architecture](docs/architecture.md) · [Benchmarks](docs/benchmarks.md) · [License](docs/license.md) · [FAQ](docs/faq.md)

Facts below were checked against Amazon's launch post, the Bedrock model card, and the Hugging Face model card on 2 December 2026. Prices, routing, and serving flags change. Use the official pages linked at the bottom when you deploy.

## Download Amazon Ergo

The smallest checkpoint is **626 GB**. A desktop PC is the wrong machine. Plan for a multi-GPU server, or skip the download and use Bedrock.

| Precision | Hugging Face repo | Download size | Use it when |
| --- | --- | --- | --- |
| MXFP4 | [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) | 626 GB | Default self-host checkpoint. Routed experts are 4-bit. |
| MXFP8 | [Amazon-FMR/Ergo-mxfp8](https://huggingface.co/Amazon-FMR/Ergo-mxfp8) | 1.17 TB | Higher-precision experts. |
| BF16 | [Amazon-FMR/Ergo-bf16](https://huggingface.co/Amazon-FMR/Ergo-bf16) | 2.22 TB | Full precision. vLLM can quantize this to MXFP8 at load. |
| DSpark draft | [Amazon-FMR/Ergo-dspark](https://huggingface.co/Amazon-FMR/Ergo-dspark) | 6.48 GB | Optional 5-layer speculative-decoding draft. Not the target model. |

```bash
# MXFP4 target weights. Needs git-lfs and about 626 GB free.
huggingface-cli download Amazon-FMR/Ergo
```

Serving recipes: [vLLM](https://recipes.vllm.ai/Amazon-FMR/Ergo) and [SGLang](https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo), both from day one. Details in [Self-host](docs/self-host.md).

## Specifications

| | Amazon Ergo-1.0 |
| --- | --- |
| Developer | Amazon Frontier Model Research (FMR) |
| Released | 1 December 2026, AWS re:Invent |
| Parameters | 1.1 trillion total, 55 billion active per token |
| Architecture | Mixture-of-experts transformer, text only |
| Experts | 256 routed, 8 active per token, plus 1 shared expert |
| Context | 1,048,576 tokens |
| Max output | 131,072 tokens (counts inside the context) |
| Reasoning | Always on. `reasoning_effort: none` returns HTTP 400 on Bedrock |
| Modalities | Text in, text out. This release does not read images, screenshots, or diagrams |
| Knowledge cutoff | May 2026 on the Bedrock card. June 2026 on the Hugging Face card |
| License | [Amazon Ergo Open-Weights License](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md) |

## Two ways to run it

**Amazon Bedrock**, if you want speed without the download. Global cross-Region inference is **$1.00** per million input tokens and **$3.00** per million output tokens. Cached input reads are **$0.03**. Amazon says standard serving on Trainium3 is over **400 output tokens per second**. Turbo mode, a limited preview on Trainium3SR, reaches **2,200** tokens per second. Turbo pricing was not announced at launch.

Call an inference profile, not the base model id:

| Profile | Id | When |
| --- | --- | --- |
| Global | `global.amazon.ergo-1.0` | No data-residency constraint. Lower per-token price. |
| US | `us.amazon.ergo-1.0` | Keep processing inside the United States. $1.10 / $3.30 per million input / output tokens. |

`amazon.ergo-1.0` cannot be invoked in-Region. A direct call returns a 400.

```python
import boto3

client = boto3.client("bedrock-runtime", region_name="us-west-2")
response = client.converse(
    modelId="global.amazon.ergo-1.0",
    messages=[{"role": "user", "content": [{"text": "Summarize this repo in five bullets."}]}],
    inferenceConfig={"maxTokens": 8192},
)
print(response["output"]["message"]["content"][0]["text"])
```

Set the output limit to at least 8,192 tokens. Ergo spends part of that budget on reasoning before it answers. Full setup, IAM, and coding-tool config: [Bedrock](docs/bedrock.md).

**Your own hardware**, if you need the weights on a private cluster. vLLM publishes a day-0 image, `vllm/vllm-openai:amazon-fmr-ergo`, verified on NVIDIA GB300, GB200, B300, and 8× H200. SGLang serves the same checkpoints, including on Vera Rubin. See [Self-host](docs/self-host.md).

Coding harnesses that Amazon documents for the Bedrock endpoint: Claude Code through a LiteLLM proxy, Codex, OpenCode, and Kiro. Fine-tuning is on SageMaker AI.

## What the benchmarks say

Amazon reports that, among U.S. open-weights models, Ergo is first on all seven coding benchmarks it published. Among every open-weights model in that comparison, it is first on four of the seven. Kimi K3.1 Pro, which is not a U.S. model, scores higher on several public tests. Current closed models score higher on Amazon's own software-engineering suite.

Scores are pass@1 unless noted. Unmarked scores are Amazon's runs. A dagger means an independent public leaderboard. Full table and caveats: [Benchmarks](docs/benchmarks.md).

| Benchmark | Ergo | Kimi K3.1 Pro | Who is ahead |
| --- | --- | --- | --- |
| DeepSWE | 74.2 | 77.9 | Kimi |
| FrontierSWE v2 (score) | 31.5 | 29.3 | Ergo |
| Terminal-Bench 4.0 | 46.2 | 63.3 | Kimi |
| FMR-Bench AI SWE (Amazon internal) | 65.4 | 58.6 | Ergo |
| FMR-Bench Ultra Long Horizon (Amazon internal) | 20.5 | 13.1 | Ergo |
| AutomationBench-AA † | 70.0 | 73.3 | Kimi |

On the same internal AI SWE set, Amazon places current closed models well ahead of Ergo: Opus 5.5 at 85.3 and GPT-6 Astra at 80.8, against Ergo at 65.4. Amazon also says Ergo beats the previous closed generation on that set (GPT-5.5 at 55.3, Opus 4.8 at 40.8).

Amazon's speed and cost comparison on AI SWE: 14.3 minutes and $1.41 per task, which they describe as about 50% faster and about 10% cheaper than Kimi K3.1 Pro.

## License, in one paragraph

The weights are free to run, fine-tune, modify, redistribute, and ship inside a commercial product, if you keep the license with the weights and follow the acceptable use policy. A separate written agreement with Amazon is required only if you sell hosted access to Ergo (or a customized Ergo) as a model-as-a-service and your group's gross revenue exceeds US$20 million in any 12 months. Internal use, and using Ergo as a component of your own product, is outside that clause. This is not an OSI open-source license. Read [License](docs/license.md) before you serve it to third parties.

## FAQ

**Can I download Amazon Ergo today?**
Yes. The MXFP4 weights are at [huggingface.co/Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo). The download is 626 GB. MXFP8 is 1.17 TB and BF16 is 2.22 TB.

**Is Amazon Ergo open source?**
It is open-weights. You can download, study, fine-tune, and ship the weights under the Amazon Ergo Open-Weights License. That license adds an acceptable use policy and a revenue condition for large model-as-a-service businesses. It is not an OSI-approved open-source license.

**How big is the context window?**
1 million tokens, with a maximum generation of 128K tokens. Output tokens count toward the context.

**Does Amazon Ergo read images?**
No. This release is text in, text out.

**What hardware do I need to self-host it?**
vLLM's day-0 recipes start at one 8-GPU node for B300 (MXFP4) or H200 (MXFP4), and two trays for GB300 and GB200. Bedrock is the practical path if you do not already run that class of cluster.

**What is the Bedrock model id?**
`global.amazon.ergo-1.0` or `us.amazon.ergo-1.0`. Do not call `amazon.ergo-1.0` directly.

More questions: [FAQ](docs/faq.md).

## Official sources

- Launch post: [Introducing Amazon Ergo](https://www.aboutamazon.com/amazon-ergo)
- Product page: [aws.amazon.com/products/ergo](https://aws.amazon.com/products/ergo/)
- Bedrock model card: [Amazon Ergo-1.0](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- Coding tools: [Claude Code, Codex, OpenCode, Kiro](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html)
- Weights and license: [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- Service card: [Responsible AI, Amazon Ergo](https://docs.aws.amazon.com/ai/responsible-ai/amazon-ergo/overview.html)
- Day-0 serving: [vLLM](https://vllm.ai/blog/2026-12-01-amazon-ergo) · [SGLang and Miles](https://www.lmsys.org/blog/2026-12-01-amazon-ergo/)

The guide text in this repository is [MIT](LICENSE). The model weights are not, and they are not included here.
