# Self-host Amazon Ergo

Ergo is built to be served, not to fit on a laptop. The MXFP4 checkpoint is 626 GB. Day-0 engines are vLLM and SGLang.

- vLLM recipe: <https://recipes.vllm.ai/Amazon-FMR/Ergo>
- vLLM launch notes: <https://vllm.ai/blog/2026-12-01-amazon-ergo>
- SGLang cookbook: <https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo>
- SGLang and Miles notes: <https://www.lmsys.org/blog/2026-12-01-amazon-ergo/>

Copy the command from those pages when you deploy. Flags below describe the shape of the day-0 setups. They will move as the kernels do.

## vLLM

Image: `vllm/vllm-openai:amazon-fmr-ergo` (`x86_64` and `arm64`). The Rust frontend is on by default.

| Hardware | Footprint vLLM published | Parallelism | Notes |
| --- | --- | --- | --- |
| GB300 | 2 trays (8 GPUs); 4 trays optional | DP2×TP4, EP8 | DeepGEMM MegaMoE, selective FP8 KV |
| GB200 | 2 trays for MXFP4; 4 for MXFP8 or BF16 | DP2×TP4, EP8 | Same kernel family |
| B300 | 1 node, 8 GPUs | TP8, EP8 | The smallest NVIDIA recipe they highlight |
| H200 | 1 node, 8 GPUs, MXFP4 | DP2×TP4, EP8 | Marlin W4A16. Two nodes for MXFP8 |

A single-node B300 launch turns on expert parallelism, the Ergo reasoning parser, the Ergo tool-call parser, selective FP8 KV for the long layers, and the DSpark draft:

```bash
docker run --gpus all --ipc=host -p 8000:8000 \
  vllm/vllm-openai:amazon-fmr-ergo \
  vllm serve Amazon-FMR/Ergo \
    --tensor-parallel-size 8 \
    --enable-expert-parallel \
    --reasoning-parser ergo \
    --tool-call-parser ergo --enable-auto-tool-choice
```

Add the kernel, KV, and speculative flags from the vLLM recipe before you treat this as a production command. The published speculator is `Amazon-FMR/Ergo-dspark` with 8 draft tokens. On 8× B300, vLLM measured that fixed draft lifting single-user decode from 101 to about 301 tokens per second, and aggregate throughput at concurrency 256 by about 1.66×. Those numbers are vLLM's SPEED-Bench figures for MXFP4, not Amazon Bedrock figures.

```bash
curl http://localhost:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "Amazon-FMR/Ergo",
    "messages": [{"role": "user", "content": "List the files you would open first in a Python service repo."}]
  }'
```

If several data-parallel ranks sit behind a router, pin each multi-turn session to one rank so the prefix cache hits. vLLM points at `X-Session-ID` for `vllm-router`.

## SGLang

SGLang serves MXFP4, MXFP8, and BF16, and documents NVIDIA Vera Rubin, GB300, B300, and B200. On SemiAnalysis AgentX coding-agent traces with MXFP4, LMSYS reported up to 76,115 tokens/s per GPU on Vera Rubin and 43,874 on GB300, with a single stream at 655 tokens/s on Vera Rubin. Use their cookbook for the launch command. Miles has day-0 reinforcement-learning post-training.

## What you take on when you self-host

- You store and protect prompts, outputs, and any fine-tune data. Bedrock's zero data retention does not apply.
- You choose guardrails. The weights will follow the policy you serve them with.
- You need the [Amazon Ergo Open-Weights License](license.md) attached to any redistribution of the weights.
- A model-as-a-service business above the license's revenue threshold needs a separate agreement with Amazon before it offers Ergo.

## Fine-tuning

Amazon points customers who want managed training at SageMaker AI. vLLM also documented a day-0 LoRA reinforcement-learning path with SkyRL on GB200 trays. That path is a research stack, not the Bedrock product. Start from the SkyRL and vLLM posts if you are running your own post-training.
