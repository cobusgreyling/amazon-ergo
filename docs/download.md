# Download Amazon Ergo weights

Amazon publishes Ergo on Hugging Face under the [Amazon-FMR](https://huggingface.co/Amazon-FMR) organization. This guide does not mirror the checkpoints.

| Checkpoint | Repository | Size | What it is |
| --- | --- | --- | --- |
| MXFP4 target | [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) | 626 GB | Default weights. Routed experts stored in MXFP4. Attention and the shared expert stay higher precision. |
| MXFP8 target | [Amazon-FMR/Ergo-mxfp8](https://huggingface.co/Amazon-FMR/Ergo-mxfp8) | 1.17 TB | Same model, 8-bit experts. |
| BF16 target | [Amazon-FMR/Ergo-bf16](https://huggingface.co/Amazon-FMR/Ergo-bf16) | 2.22 TB | Least compressed target. vLLM can quantize it to MXFP8 while loading. |
| DSpark draft | [Amazon-FMR/Ergo-dspark](https://huggingface.co/Amazon-FMR/Ergo-dspark) | 6.48 GB | Separate 5-layer draft for speculative decoding. Dense, not MoE. BF16, Markov rank 256, block size 8. vLLM describes a 32,768-token sliding window. |

vLLM's parameter breakdown puts the model at about **1,105.6 billion** weights. Nearly 98% of them are routed experts, which is why the MXFP4 download is so much smaller than BF16.

## Get the default checkpoint

```bash
pip install -U "huggingface_hub[cli]"
huggingface-cli download Amazon-FMR/Ergo --local-dir ./Ergo-mxfp4
```

You need Git LFS if you clone the repo instead of using `huggingface-cli`. Log in first if the hub asks for a token. Accept the model license on the Hugging Face page before the download starts.

## Which file to download

- Start with **MXFP4** unless a serving recipe tells you otherwise. It is the checkpoint vLLM and SGLang use in their fastest published recipes.
- Use **MXFP8** when you want more numeric headroom and you have the disk and GPU memory.
- Use **BF16** for reference numerics or for a conversion pipeline.
- Download **Ergo-dspark** only if you are turning on speculative decoding. It is not a standalone coding model.

Disk space should be larger than the advertised download. Hub caches and unpacked shards both sit on disk during the transfer.

## Where the weights are documented

- Model card and license: <https://huggingface.co/Amazon-FMR/Ergo>
- Launch post, including the same size table: <https://www.aboutamazon.com/amazon-ergo>
- vLLM checkpoint notes: <https://vllm.ai/blog/2026-12-01-amazon-ergo>
- SGLang checkpoint notes: <https://www.lmsys.org/blog/2026-12-01-amazon-ergo/>
