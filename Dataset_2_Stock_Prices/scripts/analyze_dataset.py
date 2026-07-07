"""Run the complete analysis for US Stock Prices."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
PROJECT = next(parent for parent in HERE.parents if (parent / "analytics_pipeline.py").exists())
sys.path.insert(0, str(PROJECT))

from analytics_pipeline import run_one_dataset

if __name__ == "__main__":
    run_one_dataset("Dataset_2_Stock_Prices")
