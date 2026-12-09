"""Run one registered ordinary-round SPARC-FL evaluation setting."""

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PLANS = {
    "30": "review2_07_passive_fr30_seed42.json",
    "40": "review2_03_passive_seed42.json",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prevalence", choices=PLANS, default="40")
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--list", action="store_true", help="List the settings in the selected plan")
    selection.add_argument("--run", metavar="ID", help="Run a setting from the selected plan")
    parser.add_argument("--data-dir", type=Path, default=Path("data_cache"))
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()

    plan = json.loads((ROOT / "configs" / PLANS[args.prevalence]).read_text(encoding="utf-8"))
    settings = {entry["id"]: entry for entry in plan["experiments"] if entry["variant"] == "passive"}
    if args.list:
        print("\n".join(settings))
        return
    if args.run not in settings:
        parser.error(f"Unknown setting {args.run!r}. Use --list to see the available IDs.")
    if (args.output_dir / args.run).exists():
        parser.error("The run's output directory already exists. Choose a new --output-dir.")

    from review2_config import ReviewConfig
    from train_review2 import run_experiment

    config = ReviewConfig(**{
        **plan["defaults"],
        **settings[args.run]["config"],
        "run_name": args.run,
        "data_dir": str(args.data_dir.resolve()),
        "output_dir": str(args.output_dir.resolve()),
        "download_data": True,
    })
    print(run_experiment(config, variant="passive"))


if __name__ == "__main__":
    main()
