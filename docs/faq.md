# Amazon Ergo FAQ

Short answers for the questions people search. Each one points at the official source. Checked 2 December 2026.

## What is Amazon Ergo?

Amazon Ergo is the first open-weights model from Amazon Frontier Model Research. It is a 1.1 trillion parameter mixture-of-experts model aimed at software engineering and long-running agent work. 55 billion parameters are active for each token. Amazon announced it on 1 December 2026 at AWS re:Invent.

<https://www.aboutamazon.com/amazon-ergo>

## Can I download Amazon Ergo today?

Yes. The weights are on Hugging Face now.

- MXFP4, 626 GB: <https://huggingface.co/Amazon-FMR/Ergo>
- MXFP8, 1.17 TB: <https://huggingface.co/Amazon-FMR/Ergo-mxfp8>
- BF16, 2.22 TB: <https://huggingface.co/Amazon-FMR/Ergo-bf16>

You can also skip the download and call it on Amazon Bedrock.

## How big is Amazon Ergo?

1.1 trillion parameters total. About 55 billion run for each token. The context window is 1,048,576 tokens. The longest reply is 131,072 tokens. The smallest download is 626 GB.

## Is Amazon Ergo open source?

It is open-weights under the Amazon Ergo Open-Weights License. You can run, fine-tune, redistribute, and sell products that include it, within that license. Large companies that sell access to the model itself as a hosted API need a separate Amazon agreement once group revenue passes US$20 million in a 12-month period. It is not an OSI open-source license. See [License](license.md).

## How much does Amazon Ergo cost?

On Bedrock, Global cross-Region pricing at launch was $1.00 per million input tokens, $0.03 per million cached input tokens, and $3.00 per million output tokens. The US profile was $1.10, $0.033, and $3.30. Cache writes are extra. The weights themselves are free to download. Self-hosting costs whatever GPUs you assign to it. Confirm live prices at <https://aws.amazon.com/bedrock/pricing/>.

## What is the Amazon Ergo model id on Bedrock?

`global.amazon.ergo-1.0` or `us.amazon.ergo-1.0`. The base id `amazon.ergo-1.0` is not a valid in-Region invoke target.

## What is the context window?

1 million tokens. Output is capped at 128K, and those output tokens sit inside the 1M window.

## Can Amazon Ergo see images?

No. This release is text in, text out. It cannot read screenshots or diagrams.

## Does Amazon Ergo always reason?

Yes. On Bedrock, setting reasoning effort to `none` returns a 400 error. Give the call at least 8,192 output tokens, because reasoning uses part of the budget before the visible answer.

## What hardware do I need?

vLLM's published day-0 recipes use an 8-GPU B300 or H200 node for MXFP4, and two GPU trays for GB300 and GB200 MXFP4. SGLang also documents Vera Rubin. If you do not have that hardware, use Bedrock. See [Self-host](self-host.md).

## Which serving stack supports Ergo?

vLLM and SGLang on day one. vLLM image: `vllm/vllm-openai:amazon-fmr-ergo`. An optional draft checkpoint, `Amazon-FMR/Ergo-dspark`, is for speculative decoding.

## How does Amazon Ergo compare with Kimi K3.1 Pro?

On Amazon's own table, Kimi K3.1 Pro is ahead on DeepSWE (77.9 vs 74.2), Terminal-Bench 4.0 (63.3 vs 46.2), and AutomationBench-AA (73.3 vs 70.0). Ergo is ahead on FrontierSWE v2 (31.5 vs 29.3) and on Amazon's internal FMR-Bench coding rows, including AI SWE (65.4 vs 58.6). Amazon also says Ergo was faster and cheaper per AI SWE task in their harness: 14.3 minutes and $1.41, versus 21.7 minutes and $1.58. See [Benchmarks](benchmarks.md).

## How does it compare with closed models?

On Amazon's internal AI SWE, Opus 5.5 scored 85.3 and GPT-6 Astra 80.8, with Ergo at 65.4. On DeepSWE, Amazon's chart places Ergo (74.2) above Opus 5.5 (71.3) and GPT-6 Astra (71.2), and below Kimi. On Terminal-Bench Science, the closed models are far ahead. The model is specialized. One row is not the whole story.

## When is the knowledge cutoff?

The Bedrock model card says May 2026. The Hugging Face model card says June 2026. Use the card for the copy you are running, and do not treat either date as a promise about today's APIs.

## Can I fine-tune Amazon Ergo?

Yes. Amazon documents customization on SageMaker AI. The license allows fine-tuning. You are responsible for evaluating a fine-tune you host yourself.

## Can I use Amazon Ergo with Claude Code or Codex?

Yes, through Amazon Bedrock. AWS documents Claude Code via a LiteLLM proxy, plus Codex, OpenCode, and Kiro. Setup: <https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html>

## Is my Bedrock data used for training?

Amazon says no. On Bedrock, Ergo runs with zero data retention and zero operator access, on the AWS Nitro System. That promise is about the Bedrock service. It does not describe a server you run from the Hugging Face weights.

## Who built Amazon Ergo?

Amazon Frontier Model Research, the team behind the Amazon-FMR Hugging Face org. It is an Amazon model, not a rebrand of another lab's weights.

## Is this repository official?

No. Official pages are listed in the [README](../README.md). This repo is a guide so the specs, download links, model ids, and license terms are easy to find.
