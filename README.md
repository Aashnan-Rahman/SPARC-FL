# SPARC-FL

**Statistical Peer Auditing with Repeated Confirmation for Free-Rider Detection in Federated Learning**

Federated learning lets clients train a shared model without sending their raw data to a central server. A free rider can receive that model while returning a fabricated update and skipping local training. SPARC-FL detects this behavior using the updates that clients already return during ordinary training.

The server compares each update's norm and the distribution of that norm across layers with those of peers selected for the same audit slot. Statistical removal requires repeated evidence from the same statistic across audit slots and cycles. A separate rule handles exact model sendback. The detector adds no client training, auxiliary models or messages.

## Evaluation

The supplied plans cover **MNIST and CIFAR-10**, IID and non-IID partitions, four simulated free-rider strategies, and 30% and 40% free-rider prevalence. Each of the 32 settings used 100 clients, 100 rounds, and one repetition at seed 42. SPARC-FL removed all **1,120 free riders** in this grid with **zero honest removals**. Removal was complete by round 30 in 31 settings. At most 1.2% of honest responses were withheld.

These results apply to the four tested non-adaptive strategies. Statistical certification requires at least ten nominated clients when 100 are active. The server needs access to individual client updates.

## Run an experiment

Use Python 3.10 or newer in a virtual environment, then install the dependencies from the repository root:

```sh
python -m pip install -r requirements.txt
python run_sparc_fl.py --prevalence 40 --list
python run_sparc_fl.py --prevalence 40 --run passive_mnist_noniid_FR3_fr40_seed42
```

Select `--prevalence 30` to use the 30% plan. The runner downloads the benchmark dataset on first use and writes per-round metrics, audit decisions, and the final detection summary to `results/<run-id>/`. Use `--data-dir` and `--output-dir` to choose other locations. The study configurations use CPU execution.

In the historical CSV format, `global_metrics.csv` uses `num_trapped` for the number of selected audit responses. For actual perturbed-model delivery, use the `was_trapped` field in `client_metrics.csv`, which stays zero for ordinary SPARC-FL runs.

## Repository layout

| Path | Role |
| --- | --- |
| `run_sparc_fl.py` | Command-line entry point for the ordinary-round study runs |
| `train_review2.py` | Federated training loop and audit scheduling |
| `server/v15_certificate_memory.py` | Statistical certificates and repeated confirmation |
| `clients/` | Simulated client behaviors used in evaluation |
| `configs/` | The 30% and 40% evaluation plans |

This repository contains a curated export of the study implementation. The imported code and experiment plans retain their original commit timestamps.
