import unittest
import csv
import json
from fractions import Fraction as F
from pathlib import Path
from scripts.inputs import read
from scripts.math_check import solve
from scripts.tool_check import check

root=Path(__file__).resolve().parents[1]


class Arithmetic(unittest.TestCase):
    scores=dict(accuracy="0.9970", precision="0.0000", sensitivity="0.0000",
                f1="0.0000",specificity="1.0000",dice="0.0000")

    def calc(self,rule="half_even",defined=False,e="1e-8"):
        return solve(202752000,self.scores,rule,defined,F(e))

    def test_bounds(self):
        self.assertEqual(self.calc()["bounds"],dict(tp=[0,0],fp=[0,10108],
                         fn=[588011,618393],tn=[202133607,202153881]))

    def test_defined(self):
        self.assertEqual(self.calc(defined=True)["bounds"]["fp"][0],1)

    def test_ties(self):
        self.assertEqual(self.calc()["bounds"],self.calc("half_up")["bounds"])

    def test_adjustment(self):
        self.assertEqual(self.calc(e="0")["matrices"]-self.calc()["matrices"],1)

    def test_truncation(self):
        self.assertFalse(self.calc("truncate")["feasible"])
        self.assertEqual(self.calc("truncate",e="0")["bounds"]["fp"],[0,0])

    def test_library(self):
        a=check(self.scores,202752000,22,"half_even",False,F("1e-8"),F("1e-5"))
        self.assertEqual(a["termination"],"complete")
        self.assertFalse(a["unresolved"])
        for k,v in self.calc()["bounds"].items():
            self.assertEqual(a["bounds"][k],v)

    def test_witnesses(self):
        for tp,fp,fn,tn,*_ in self.calc()["witnesses"]:
            self.assertEqual(tp+fp+fn+tn,202752000)
            self.assertEqual(f"{tn/(tn+fp+1e-8):.4f}","1.0000")
            self.assertEqual(f"{tn/202752000:.4f}","0.9970")
            self.assertEqual(F(tn+fp,202752000)-F(tn,202752000),F(fp,202752000))

    def test_case_conventions(self):
        def dice(a,b):
            return (2*len(a&b)+1e-5)/(len(a)+len(b)+1e-5)
        self.assertEqual(dice(set(),set()),1)
        self.assertEqual(dice({1},{1}),1)
        for a,b in [({1},{2}),({1},set()),(set(),{2})]:
            self.assertTrue(0<dice(a,b)<0.00005)


@unittest.skipUnless((root/"data/training_history.csv").exists(),"aggregate inputs missing")
class Archive(unittest.TestCase):
    def test_epochs(self):
        c,h,m,s,b,p=read(root)
        self.assertEqual((len(h),b,p),(17,12,16))
        self.assertEqual((h[b-1]["checkpoint_loss"],h[b-1]["val_dice_coefficient_metric"],
                          h[p-1]["val_dice_coefficient_metric"]),("0.01148","0.0693","0.0878"))
        self.assertEqual(s,Arithmetic.scores)

    def test_tables(self):
        for f in (root/"tables").glob("*.csv"):
            tex=f.with_suffix(".tex").read_text()
            with f.open(newline="") as stream:
                for row in csv.reader(stream):
                    self.assertIn(" & ".join(row).replace("_",r"\_").replace(">",r"$>$"),tex)

    def test_results(self):
        a=json.loads((root/"results/masktally.json").read_text())
        self.assertEqual(len(a),6)
        for row in a.values():
            self.assertEqual(row["termination"],"empty" if row["status"]=="impossible" else "complete")
            self.assertFalse(row["unresolved"])

