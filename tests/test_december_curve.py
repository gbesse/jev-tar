import random
import unittest
from jev_tar.core import family_propagate
from jev_tar.family_workload import family_workload_curve

class FamilyCurveRegression(unittest.TestCase):
    def test_curve_matches_reference_at_ties_and_repeated_cutoffs(self):
        randomizer=random.Random(44)
        rows=[dict(id=str(n),family_id=randomizer.choice((None,"","a","b","c")),
                   responsive_score=randomizer.choice((0,0.25,0.5,1))) for n in range(60)]
        cutoffs=[1,0,0.5,0.5,0.25]
        curve=family_workload_curve(rows,cutoffs)["points"]
        self.assertEqual([row["cutoff"] for row in curve],cutoffs)
        for cutoff,point in zip(cutoffs,curve):
            marked,counts=family_propagate(rows,cutoff)
            self.assertTrue(all(point[key]==value for key,value in counts.items()))
            self.assertEqual(point["review_units"],len({("family",r["family_id"]) if r["family_id"] else ("single",r["id"]) for r in marked if r["in_review"]}))
