# Amazon Ergo license

The weights use the **Amazon Ergo Open-Weights License**, dated 1 December 2026. The text that controls is the one published with the checkpoint:

<https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md>

This page is a reading guide. It is not the license, and it is not legal advice. If you redistribute weights or sell access, have counsel read the original.

The guide files in this GitHub repository are under the MIT license in the repo root. That MIT license does not cover Ergo's weights. This repository does not contain the weights.

## What the grant covers

Amazon grants a free license to use, run, deploy, copy, fine-tune or otherwise modify, merge, publish, distribute, sublicense, and sell copies of the model and its documentation. People you give the model to can do the same, subject to the conditions.

## Conditions that matter in practice

1. Keep the license with every copy or substantial portion of the model.
2. Follow applicable law and the Acceptable Use Policy attached to the license.
3. If you and your affiliates run a **model-as-a-service** business, and group gross revenue exceeds **US$20,000,000** in any consecutive 12 months, you need a separate written agreement with Amazon before you offer Ergo, or a customized Ergo, as part of that business.
4. Do not use Ergo, or help others use it, to reconstruct the data it was trained on.

"Model as a service" in this license means giving third parties access to the model through an API or a hosted endpoint. The revenue clause does **not** apply to:

- internal use, research, or commercial activity that is not a model-as-a-service business
- using Ergo as a component that powers features of your own product, when that product is not itself a model-as-a-service business

So an application that calls Ergo behind your product is treated differently from a business whose product is hosted access to Ergo. The second one hits the clause once the revenue threshold is crossed.

Which Amazon entity you contract with depends on location. The license names Amazon Media EU S.à r.l. for the EEA, Switzerland, and the United Kingdom, and Amazon.com Services LLC elsewhere.

## Acceptable use

The policy attached to the license prohibits uses that include illegal or fraudulent activity, intentional disinformation, violating other people's rights or privacy, unlawful tracking, misappropriating intellectual property, spam, and intentionally circumventing safety measures or alignment to restore behavior Amazon disabled. Read the exhibit. The list on this page is not complete.

## What this license is not

- It is not the MIT, Apache-2.0, or Llama-style community license, and Hugging Face tags it as a custom license rather than OSI open source.
- It does not put Bedrock's zero-data-retention terms onto a cluster you run yourself. Those terms are a property of the Bedrock service.
- It does not let you drop the license file when you redistribute a fine-tune. The fine-tune is still a copy or derivative of the model.

## EU AI Act notes Amazon publishes

Amazon says Amazon Media EU S.à r.l. is the provider that placed the model on the EU market. The public summary of training content is linked from the model card. Rightsholders with a complaint under the Copyright Chapter of the GPAI Code of Practice are directed to gpai-models@amazon.com. A privacy contact for personal information in outputs is linked from the model card as well.

## If you only want to try the model

Calling `global.amazon.ergo-1.0` or `us.amazon.ergo-1.0` on Bedrock does not require you to download the weights. You still have to follow the license and the acceptable use policy, and you pay the Bedrock rates.
