# Usage: python3 parse_perframe.py NAME [NAME...]  (reads data/NAME_perframe.txt from analyze_video.sh, writes data/NAME_frames.csv and data/summary_stats.json)
import csv,json,statistics as st
out={}
import sys
for k in sys.argv[1:]:
    rows=[];cur=None
    for line in open(f'data/{k}_perframe.txt'):
        if line.startswith('frame:'):
            p=line.split(); cur={'frame':int(p[0][6:]),'t':float(p[2][9:])}; rows.append(cur)
        else:
            a,b=line.strip().split('=');n=a.split('.')[-1]
            if n in('YAVG','YMIN','YMAX','SATAVG','HUEMED','YDIF','UAVG','VAVG','score','mafd'): cur[n]=float(b)
    # classify
    shot=0; shots=[0]; lastcut=-99
    for r in rows:
        r['is_title_card']= r['YAVG']<25 and r['YMAX']>150 and r['SATAVG']<4   # black card with white text
        r['is_black']= r['YMAX']<40
        r['duplicate_of_prev']= r['frame']>0 and r['YDIF']<0.05
        if r.get('score',0)>=8 and r['frame']-lastcut>3: shot+=1; shots.append(r['frame']); lastcut=r['frame']
        r['shot_id']=shot
    with open(f'data/{k}_frames.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['frame','t','shot_id','YAVG','YMIN','YMAX','UAVG','VAVG','SATAVG','HUEMED','YDIF','score','mafd','is_title_card','is_black','duplicate_of_prev']);w.writeheader()
        for r in rows: w.writerow({x:r.get(x) for x in w.fieldnames})
    n=len(rows); fps=30
    lens=[(b-a)/fps for a,b in zip(shots,shots[1:]+[n])]
    tc=[r for r in rows if r['is_title_card']]
    # title card segments
    segs=[];s=None
    for r in rows:
        if r['is_title_card'] and s is None:s=r['frame']
        if not r['is_title_card'] and s is not None:
            if r['frame']-s>=6: segs.append((s,r['frame']-1))
            s=None
    dup=sum(r['duplicate_of_prev'] for r in rows)
    nontc=[r for r in rows if not r['is_title_card'] and not r['is_black']]
    out[k]=dict(frames=n,duration_s=round(n/fps,2),shots=len(shots),
      shot_len_mean=round(st.mean(lens),2),shot_len_median=round(st.median(lens),2),shot_len_p10=round(sorted(lens)[len(lens)//10],2),shot_len_p90=round(sorted(lens)[9*len(lens)//10],2),
      cuts_per_min=round(len(shots)/(n/fps/60),1),
      title_card_frames=len(tc),title_card_pct=round(100*len(tc)/n,1),title_card_segments=len(segs),
      title_card_seg_len_median_s=round(st.median([(b-a+1)/fps for a,b in segs]),2) if segs else None,
      duplicate_frames=dup,duplicate_pct=round(100*dup/n,1),
      mean_YDIF_nontitle=round(st.mean(r['YDIF'] for r in nontc),3),
      median_YDIF_nontitle=round(st.median(r['YDIF'] for r in nontc),3),
      luma_mean_scenes=round(st.mean(r['YAVG'] for r in nontc),1),sat_mean_scenes=round(st.mean(r['SATAVG'] for r in nontc),1),
      first_title_card_s=round(segs[0][0]/fps,2) if segs else None)
    # find holds: runs of duplicates
    runs=[];c=0
    for r in rows:
        if r['duplicate_of_prev']:c+=1
        else:
            if c:runs.append(c+1);c=0
    out[k]['dup_run_lengths_hist']={str(x):runs.count(x) for x in sorted(set(runs))[:12]}
    out[k]['first_10_title_cards_s']=[(round(a/fps,2),round((b-a+1)/fps,2)) for a,b in segs[:10]]
    out[k]['first_15_cuts_s']=[round(x/fps,2) for x in shots[:15]]
json.dump(out,open('data/summary_stats.json','w'),indent=1); print(json.dumps(out,indent=1))
