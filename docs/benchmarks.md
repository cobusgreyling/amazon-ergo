# Amazon Ergo benchmarks

Read this page as a labeled excerpt of Amazon's launch table, not as an independent leaderboard. Amazon ran the unmarked cells. A dagger (†) is a score Amazon copied from an independently run public leaderboard. Closed models are in the launch post as reference points. They are not open weights.

Source: <https://www.aboutamazon.com/amazon-ergo> and the model card mirror at <https://openlm.ai/ergo/>. Checked 2 December 2026.

Amazon's summary of its own table:

- First among U.S. open-weights models on all seven coding benchmarks it reports.
- First or second among all open-weights models in that comparison.
- First on four of those seven among every open-weights model it compared.

Kimi K3.1 Pro is ahead on several public rows. Treat "best open model" as a claim about the U.S. column unless you have checked the row.

## Coding

| Benchmark | Metric | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Inkling 2 Small |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSWE | pass@1 | 74.2 | **77.9** | 69.5 | 59.1 | 67.3 |
| FrontierSWE v2 | score | **31.5** | 29.3 | 30.2† | 15.8 | 25.9† |
| Terminal-Bench 4.0 | pass@1 | 46.2 | **63.3** | 36.9 | 30.1 | 12.9 |
| ProgramBench | almost resolved | 23.5 | **24.1** | 14.8 | 12.7 | 12.2 |
| FMR-Bench AI SWE | pass@1 | **65.4** | 58.6 | 44.3 | 39.4 | 51.3 |
| FMR-Bench Ultra Long Horizon | pass@1 | **20.5** | 13.1 | 9.7 | 7.5 | 6.0 |
| FMR-Bench Code Quality | rubric | **32.1** | 28.1 | 19.7 | 20.4 | 26.6 |

FMR-Bench is Amazon's internal suite. AI SWE, Ultra Long Horizon, and Code Quality were not public leaderboards at launch. Amazon says the underlying tasks are held out from training and drawn from work across Amazon, including retail and chip design. That is still the builder grading its own exam.

On AI SWE, Amazon also lists closed models: Opus 5.5 at 85.3, GPT-6 Astra at 80.8, Ergo at 65.4, GPT-5.5 at 55.3, Opus 4.8 at 40.8.

On DeepSWE, the same launch post places Opus 5.5 at 71.3 and GPT-6 Astra at 71.2, both below Ergo's 74.2 and below Kimi's 77.9.

## Science, ML, and professional work

| Benchmark | Metric | Ergo | Kimi K3.1 Pro | GLM 5.3 |
| --- | --- | --- | --- | --- |
| Terminal-Bench Science 0.1 | pass@1 | 21.3 | **35.7** | 5.7† |
| FrontierML | score | 24.5 | **29.6†** | 19.6† |
| AutomationBench-AA | AA score | 70.0† | **73.3†** | 62.2† |
| GDPval-AA 1.0 | weighted | 86.2 | **89.0** | 87.4 |
| Briefcase-AA 1.1 | Elo | 1615† | **1672†** | 1498† |

Terminal-Bench Science is the row where closed models pull away. Amazon's chart lists GPT-6 Astra at 67.9 and Opus 5.5 at 61.2, against Ergo at 21.3. Amazon says this release was aimed at coding and agent work, and that science and general-knowledge scores should be read with that focus in mind.

## Speed and cost per task

On AI SWE, Amazon reports Ergo at **14.3 minutes** and **$1.41** per task, against Kimi K3.1 Pro at 21.7 minutes and $1.58. They describe that as 50% faster and about 10% cheaper. The dollar figure is their task-level measurement, not the Bedrock list price. Bedrock list price is $1 / $3 per million tokens on the Global profile.

Serving throughput is a different number:

- Bedrock on Trainium3: over 400 output tokens per second, Amazon's figure.
- Bedrock Turbo on Trainium3SR: 2,200 output tokens per second, limited preview, price not set at launch.
- Self-hosted NVIDIA numbers are in the [vLLM](https://vllm.ai/blog/2026-12-01-amazon-ergo) and [SGLang](https://www.lmsys.org/blog/2026-12-01-amazon-ergo/) posts. Do not mix them with the Bedrock 400 tok/s line.

## How to use the table

- Prefer a row whose metric matches the job. A coding-agent pass rate does not predict a science-terminal pass rate.
- Prefer a dagger when you want a score Amazon did not produce.
- Re-run anything you will bet a product on. The model card says unmarked cells are Amazon's runs.
- Expect the model to be more reliable when the agent can execute and check its own patch. Amazon says first-attempt accuracy trails the strongest closed models.
