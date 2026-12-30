import csv
import json
import re


def read(root):
    def rows(file):
        with (root/"data"/file).open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    config = json.loads((root/"data/experiment_config.json").read_text("utf-8-sig"))
    history = rows("training_history.csv")
    metrics = rows("evaluation_metrics.csv")
    assert config["training"]+config["validation"] == config["arrays"]
    assert config["validation_fraction"]*config["arrays"] == config["validation"]
    assert len(history)<=config["cap"] and len(config["grid"])==3
    best = float("inf")
    for i,row in enumerate(history,1):
        assert int(row["epoch"])==i
        for key in ("loss","accuracy","dice_coefficient_metric"):
            for prefix in ("","val_"):
                k = prefix+key
                x = float(row["raw_"+k])
                assert 0<=x<=1 and format(x,".4f")==row[k]
        loss = float(row["raw_val_loss"])
        if loss < best:
            best, selected = loss, i
            assert row["checkpoint_loss"]==format(loss,".5f") and row["event"]=="saved"
        else:
            assert not row["checkpoint_loss"]
    assert len(history)-selected==config["patience"]
    assert history[-1]["event"]=="stop and restore "+str(selected)
    scores = {r["metric"]:r["display"] for r in metrics}
    assert len(metrics)==6 and set(scores)==set("dice accuracy precision sensitivity specificity f1".split())
    for r in metrics:
        assert r["reduction"]==("case_mean" if r["metric"]=="dice" else "pooled")
        assert re.fullmatch(r"[01]\.\d{4}",r["display"])
        if r["metric"]!="accuracy":
            assert float(r["display"])==int(r["metric"]=="specificity")
    peak = max(history,key=lambda r:float(r["raw_val_dice_coefficient_metric"]))
    return config, history, metrics, scores, selected, int(peak["epoch"])

