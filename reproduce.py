from fractions import Fraction as F
from pathlib import Path
import json
import math
import os
from scripts.inputs import read
from scripts.math_check import solve
from scripts.tool_check import check


def main():
    if not __debug__:
        raise RuntimeError("Enable validation by removing Python optimization flags")
    root=Path(__file__).resolve().parent
    if not (root/"data/experiment_config.json").exists():
        raise SystemExit("Missing aggregate inputs. Extract the complete release before running.")
    os.environ["SOURCE_DATE_EPOCH"]="946684800"
    from scripts.outputs import plot,table
    for name in ("figures","results","tables"):
        (root/name).mkdir(exist_ok=True)
    c,h,metrics,scores,selected,peak=read(root)
    n=c["validation"]*math.prod(c["grid"])
    results={"sites":n,"selected":selected,"peak":peak}
    audits={}
    for name,rule,defined,adjust in [
        ("primary","half_even",False,True),("defined","half_even",True,True),
        ("half_up","half_up",False,True),("standard","half_even",False,False),
        ("truncate","truncate",False,False),("truncate_adjusted","truncate",False,True)]:
        epsilon=F(c["specificity_epsilon"]) if adjust else F(0)
        smooth=F(c["case_dice_epsilon"]) if adjust else F(0)
        r=solve(n,scores,rule,defined,epsilon)
        a=check(scores,n,c["validation"],rule,defined,epsilon,smooth)
        results[name]=r
        audits[name]=a
        assert a["termination"] in ("complete","empty") and not a["unresolved"]
        assert a["status"] in ("feasible","impossible")
        if a["termination"] in ("complete","empty"):
            assert (a["status"]=="feasible")==r["feasible"]
            for k,b in r.get("bounds",{}).items():
                assert a["bounds"][k]==b
        if smooth and r["feasible"]:
            # Spread errors evenly and replace FP by FN as needed within each bin.
            for tp,fp,fn,tn,*_ in r["witnesses"]:
                q,rem=divmod(fp+fn,c["validation"])
                assert q+1<=math.prod(c["grid"])
                case_scores=[]
                left=fp
                for i in range(c["validation"]):
                    errors=q+int(i<rem)
                    case_fp=min(errors,left)
                    left-=case_fp
                    case_fn=errors-case_fp
                    case_scores.append(smooth/(case_fp+case_fn+smooth))
                assert left==0 and sum(case_scores)/len(case_scores)<F(1,20000)
    for name,obj in [("independent",results),("masktally",audits)]:
        (root/"results"/(name+".json")).write_text(json.dumps(obj,indent=2,default=str)+"\n",encoding="utf8")
    r=results["primary"]
    table(root,"I_protocol","Saved run and reused validation protocol.",
          [["Item","Setting"],*c.items(),["completed",len(h)],["restored",selected]])
    table(root,"II_metrics","Hard predictions on reused validation volumes. Values retain printed precision.",
          [["Metric","Display","Reduction"],*[[m["metric"],m["display"],m["reduction"]] for m in metrics]])
    table(root,"bounds","Conditional marginal voxel counts under nearest rounding.",
          [["Cell","Minimum","Maximum"],*[[k,*v] for k,v in r["bounds"].items()]])
    table(root,"baseline","Grid fractions and paired accuracy gain for all-background minus model.",
          [["Quantity","Minimum","Maximum"],*[[k,*v] for k,v in r["rates"].items()]])
    table(root,"witnesses","Hypothetical endpoints and rescored pooled ratios. Empty precision set to zero.",
          [["TP","FP","FN","TN","Accuracy","Specificity","Precision","Recall","F1"],*r["witnesses"]])
    plot(root,h,selected,peak)
    print(n,"sites. Restored",selected,"Peak",peak,r["bounds"])


if __name__=="__main__":
    main()

