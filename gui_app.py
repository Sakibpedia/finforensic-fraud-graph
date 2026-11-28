"""Desktop GUI launcher for Fraud Graph Analyzer."""

from finforensic_core.gui import launch
from finforensic_fraud_graph.graph import analyze

if __name__ == "__main__":
    launch("Fraud Graph Analyzer", analyze, db_path="finforensic-fraud-graph-cases.db")
