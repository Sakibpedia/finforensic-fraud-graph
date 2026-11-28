from finforensic_fraud_graph.graph import analyze

def test_degree_ranking():
    rows = [{"from": "A", "to": "B", "amount": 10},
            {"from": "C", "to": "B", "amount": 20}]
    result = analyze(rows)
    assert result["nodes"][0]["node"] == "B"
    assert result["nodes"][0]["degree"] == 2

def test_mutual_pair():
    rows = [{"from": "A", "to": "B", "amount": 1}, {"from": "B", "to": "A", "amount": 1}]
    assert analyze(rows)["mutual_pairs"] == [["A", "B"]]
