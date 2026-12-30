from fractions import Fraction
from pathlib import Path
from importlib.metadata import distribution
import masktally
from masktally.audit import Observation, Record, Scenario, Limits, audit


def check(scores, n, cases, rule, defined, epsilon, smooth):
    package = distribution("masktally")
    assert package.version == masktally.__version__ == "1.0.0"
    assert Path(masktally.__file__).resolve() == Path(package.locate_file("masktally/__init__.py")).resolve()
    observations = tuple(Observation(k, text, places=4, rounding=rule, scale="fraction",
                                     target="foreground", reduction="case_mean" if k=="dice" else "pooled")
                         for k,text in scores.items() if k!="dice" or smooth)
    record = Record(observations, total=n, case_sizes=(n//cases,)*cases if smooth else None)
    policy = masktally.Policy(empty_precision="undefined" if defined else "zero")
    scenario = Scenario(policy=policy, specificity_epsilon=epsilon, case_dice_epsilon=smooth)
    result, = audit(record, scenarios=(scenario,), limits=Limits(max_partitions=100))
    return dict(status=result.feasibility, termination=result.termination, used=result.used,
                unresolved=result.unresolved, warnings=result.warnings, method=result.method,
                bounds={k:[v.lower,v.upper] for k,v in result.bounds.items()})

