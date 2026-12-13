import math
from bisect import bisect_left

def family_workload_curve(rows,cutoffs):
 error='Charge familiale invalide / Invalid family workload / Carga familiar inválida'
 if not isinstance(rows,list)or len(rows)>100000 or not isinstance(cutoffs,list)or not 1<=len(cutoffs)<=100:raise ValueError(error)
 seen=set()
 for r in rows:
  if not isinstance(r.get('id'),str)or not r['id']or r['id']in seen or type(r.get('responsive_score'))not in(int,float)or not math.isfinite(r['responsive_score'])or not 0<=r['responsive_score']<=1:raise ValueError(error)
  if r.get('family_id')is not None and not isinstance(r['family_id'],str):raise ValueError(error)
  seen.add(r['id'])
 sizes = {}
 peaks = {}
 scores = []
 for row in rows:
  family = ('family',row['family_id']) if row.get('family_id') else ('single',row['id'])
  score = row['responsive_score']
  sizes[family] = sizes.get(family,0)+1
  peaks[family] = max(score,peaks.get(family,score))
  scores.append(score)
 scores.sort()
 ordered = sorted((score,sizes[key]) for key,score in peaks.items())
 family_scores = [score for score,_ in ordered]
 suffix_sizes = [0]*(len(ordered)+1)
 for index in range(len(ordered)-1,-1,-1):
  suffix_sizes[index] = suffix_sizes[index+1]+ordered[index][1]
 points = []
 for cutoff in cutoffs:
  if type(cutoff) not in (int,float) or not math.isfinite(cutoff) or not 0 <= cutoff <= 1:
   raise ValueError(error)
  direct = len(scores)-bisect_left(scores,cutoff)
  family_index = bisect_left(family_scores,cutoff)
  total = suffix_sizes[family_index]
  points.append({
   'cutoff':cutoff,'direct':direct,'family_propagated':total-direct,'total_review':total,
   'review_units':len(ordered)-family_index,'family_inflation':total-direct,
  })
 return {'points':points,'effectiveness_measured':False,'independent_document_samples_assumed':False}
