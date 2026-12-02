# Amazon Ergo architecture

Ergo is a sparse mixture-of-experts transformer. Each token uses about **55 billion** of the **1.1 trillion** parameters. The figures in this page come from Amazon's launch post plus the day-0 vLLM and SGLang writeups, which were written with Amazon Frontier Model Research.

- <https://www.aboutamazon.com/amazon-ergo>
- <https://vllm.ai/blog/2026-12-01-amazon-ergo>
- <https://www.lmsys.org/blog/2026-12-01-amazon-ergo/>

## Shape

| Piece | Value |
| --- | --- |
| Total / active | 1,105.6B total, about 55B active per token |
| Layers | 64. Layer 0 is a dense MLP. Layers 1–63 are MoE. |
| Hidden size | 8,192 |
| Vocabulary | 262,144. Embedding and LM head are untied and stored in FP32. |
| Attention | Grouped-query. 64 query heads, 8 key/value heads, head dim 128. Per-head QK RMSNorm. |
| Attention pattern | 48 sliding-window layers, window 512, with RoPE. 16 global layers with no positional encoding, every 4th layer. |
| Routed experts | 256 per MoE layer, top-8, non-gated ReLU², intermediate size 4,096 |
| Shared expert | 1 per MoE layer, non-gated ReLU², intermediate size 8,192, kept in BF16 |
| Routing | Sigmoid top-k, DeepSeek-style load balancing, routed scaling about 2.83 |
| Context / max output | 1,048,576 / 131,072 |

vLLM's parameter split: routed experts 1,082.5B, attention 9.7B, shared experts 8.5B, embeddings and LM head 4.3B, dense MLP and norms 0.67B.

## Why the active count stays small

A token does not wake the whole network. In each MoE layer the router picks 8 of 256 experts and always runs the shared expert. That is the whole trick behind "1.1T parameters, 55B active." Prefill and decode cost track the active path, which is why a model this wide can still be served, and why almost all of the download size is the routed experts.

## Attention is mostly local

Three of every four layers look at a 512-token window. Every fourth layer attends over the full context and does not use a positional encoding. Only those 16 global layers hold long-range keys and values, so the KV cache for a 1M context is about a quarter of an all-global stack of the same depth. vLLM quantizes the global layers' KV to FP8 and leaves the sliding-window layers in BF16. They report about 1.91× more KV capacity at BF16 accuracy parity.

## Experts are ReLU squared, not SwiGLU

Routed and shared experts are a two-matrix block: `relu(x W_up)² W_down`. There is no gate matrix. Each expert's output is RMS-normalized with its own scale before the weighted sum, so the router weights cannot be folded into the second GEMM. Standard SwiGLU MoE kernels do not implement this. vLLM's Blackwell path uses a custom DeepGEMM MegaMoE launch. Hopper uses Marlin for the MXFP4 experts.

Residuals stay in FP32. Each block applies a pre-norm and a post-norm, then mixes the update back with a learned per-channel gate so the residual variance does not drift across 64 layers.

## Draft model

`Amazon-FMR/Ergo-dspark` is a separate 5-layer draft. It is dense, not a mixture of experts. vLLM describes a 32,768-token sliding window and a confidence head, and it proposes 8 tokens at a time. It is optional. Bedrock's 400 and 2,200 tokens-per-second figures are Amazon's Trainium numbers, not this draft's NVIDIA numbers.

## Training, as Amazon describes it

Amazon says the pretraining stack was built in 11 months on GPU clusters on AWS, with post-training on a mix of accelerators including Trainium. They describe the infrastructure as fault-tolerant and bitwise deterministic, and report 96% goodput through pretraining. They also say a scaling-law fit on smaller runs predicted the final model's loss, and that the pretraining run had no loss spikes.

Those training claims are Amazon's. The architecture table above is corroborated by the vLLM and SGLang implementation notes.

## Limits that follow from the design

- Text only. There is no vision encoder in this release.
- Reasoning is always on, so short prompts still spend output tokens.
- The training focus was coding and agent work. Amazon says general-knowledge and science benchmarks are a weaker relative spot.
- Like any coding model, it can emit code that looks finished and fails. Amazon's own guidance is to let a long-running agent test its changes, and to review them before you merge.
