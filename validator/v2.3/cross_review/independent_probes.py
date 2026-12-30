import csv, io, json, random, datetime, itertools, sys, tempfile, subprocess, os, importlib.util, pathlib, builtins
from unittest.mock import patch
from datetime import date
root=pathlib.Path(sys.argv[1])
p=root/'validate_csnrrm_v2_3.py'
spec=importlib.util.spec_from_file_location('validator',p)
V=importlib.util.module_from_spec(spec);spec.loader.exec_module(V)
def row(i,n,d='2025-04-01',t='12:00:00',note='plain'):
    return [f'CSNRRM-OBS-{i:04d}',d,t,str(i),'region','none' if i==1 else f'CSNRRM-OBS-{i-1:04d}','none' if i==n else f'CSNRRM-OBS-{i+1:04d}','sample','high',note]
def encode(rows):
    out=io.StringIO(newline='');w=csv.writer(out,lineterminator='\r\n');w.writerow(V.FIELDS);w.writerows(rows);return out.getvalue().encode('utf-8')
def cli(source,out,*args,env=None):
    proc=subprocess.run([sys.executable,str(p),str(source),'--output',str(out),*args],capture_output=True,env=env)
    return proc.returncode, json.loads(out.read_bytes()) if out.is_file() else None, proc.stderr.decode('utf-8',errors='backslashreplace')
report={}
with tempfile.TemporaryDirectory() as folder:
    t=pathlib.Path(folder)
    source=t/'synthetic.csv'
    good=encode([row(i,585) for i in range(1,586)])
    bad=good[:good.rfind(b'plain')]+b'"plain\r\n'+b'fake,extra,line\r\n'*100
    source.write_bytes(bad)
    code,r,_=cli(source,t/'malformed.json','--expected-count','585')
    report['P01_585_plus_100_lines']={'exit':code,'record_count':r['record_count'],'issue_counts':r['issue_counts'],'passed':code==1 and 'csv_parse_error' in r['issue_counts']}
    source.write_bytes(good)
    link=t/'hardlink.json';os.link(source,link);pr=subprocess.run([sys.executable,str(p),str(source),'--output',str(link)],capture_output=True)
    report['P02_hardlink']={'exit':pr.returncode,'input_preserved':source.read_bytes()==good,'passed':pr.returncode==2 and source.read_bytes()==good}
    out=t/'old.json';out.write_text('keep this')
    pr=subprocess.run([sys.executable,str(p),str(source),'--output',str(out)],capture_output=True)
    report['P03_existing']={'exit':pr.returncode,'existing_preserved':out.read_text()=='keep this','passed':pr.returncode==2 and out.read_text()=='keep this'}
    source.write_bytes(encode([row(1,1,note='line 1\nline 2')]))
    code,r,err=cli(source,t/'linebreak.json')
    report['legal_multiline']={'exit':code,'warnings':r['warnings'],'issue_counts':r['issue_counts'],'passed':code==0 and not r['issues'] and len(r['warnings'])==1}
    source.write_bytes(encode([row(1,1,note='a\0b')]))
    code,r,err=cli(source,t/'nul.json')
    report['nul']={'exit':code,'issue_counts':r['issue_counts'],'passed':code==1 and 'csv_parse_error' in r['issue_counts']}
    source.write_bytes(encode([row(1,1)]))
    pr=subprocess.run([sys.executable,str(p),str(source),'--output',str(t/'emptycutoff.json'),'--max-date='],capture_output=True)
    report['P05_empty_cutoff']={'exit':pr.returncode,'passed':pr.returncode==2 and not (t/'emptycutoff.json').exists()}
    code,r,err=cli(source,t/'cutoff.json','--max-date','2024-12-31')
    report['P11_cutoff_forwarded']={'exit':code,'issue_counts':r['issue_counts'],'passed':code==1 and 'date_after_max_date' in r['issue_counts']}
    # Deterministically model another writer replacing the exclusively-created output
    # between creation and a failed write. All data is disposable and synthetic.
    dst=t/'race.json'; moved=t/'moved.json'; valuable=t/'valuable.json'; valuable.write_bytes(b'KEEP: pre-existing valuable file')
    class SimulatedWriteFailure:
        def __init__(self, handle): self.handle=handle
        def __enter__(self): return self
        def __exit__(self,*args): self.handle.close()
        def write(self,data):
            os.replace(dst,moved)
            os.replace(valuable,dst)
            raise OSError('simulated disk write failure after concurrent replacement')
    def replacement_open(path,mode):
        return SimulatedWriteFailure(builtins.open(path,mode))
    with patch.object(V,'open',replacement_open,create=True):
        try: V.write_new_file(dst,b'new result')
        except OSError as exc: error=str(exc)
    report['new_concurrent_cleanup_race']={'simulated_error':error,'replacement_file_survived':dst.exists(),'valuable_bytes_lost_from_original_and_destination':not valuable.exists() and not dst.exists(),'original_created_file_exists_at_moved_path':moved.exists(),'expected_safe':True,'passed':dst.exists() and dst.read_bytes()==b'KEEP: pre-existing valuable file'}
    # Log injection via invalid ID containing literal newline: structural error still caught.
    rr=row(1,1,note='line\n2');rr[0]='bad-id\nFAKE: message'
    source.write_bytes(encode([rr]))
    code,r,err=cli(source,t/'log.json')
    report['new_warning_log_boundary']={'exit':code,'issue_counts':r['issue_counts'],'stderr':err,'unescaped_injected_line': '\nFAKE: message' in err,'passed': '\nFAKE: message' not in err}
    # The mutation runner accepts a fully skipped test selection as a surviving mutant.
    # No production code executed here for this check.
    # Independent time oracle: date.ordinal + seconds, possible-time interval inclusive in microseconds.
    cases=[('0001','unknown'),('9998','unknown'),('2024','unknown'),('2025','unknown'),('2024-02-29','unknown'),('2024-02-29','00:00:00'),('2024-02-29','23:59:59'),('2025-01-01','unknown'),('2025-01-01','12:34:56'),('9998-12-31','23:59:59')]
    U=86400000000
    def oracle(d,tim):
        if len(d)==4:
            s=date(int(d),1,1).toordinal()*U;e=date(int(d)+1,1,1).toordinal()*U-1;return (s,e)
        s=date.fromisoformat(d).toordinal()*U
        if tim=='unknown':return s,s+U-1
        h,m,s2=map(int,tim.split(':'));x=s+(h*3600+m*60+s2)*1000000;return x,x
    def overlap(a,b):return a[0]<=b[1] and b[0]<=a[1]
    def tie(a,b):return a[0]==a[1]==b[0]==b[1]
    seed=76130;rng=random.Random(seed)
    mismatch=[]
    for k in range(1200):
        picks=[rng.choice(cases) for _ in range(rng.randint(1,20))]
        intervals=[oracle(*x) for x in picks];n=len(picks)
        source.write_bytes(encode([row(i,n,*pair) for i,pair in enumerate(picks,1)]))
        res=V.validate(source,expected_count=n)
        expected_adj={i+1 for i in range(1,n) if intervals[i-1][0]>intervals[i][1]}
        expected_non={i+1 for i in range(2,n) if any(a[0]>intervals[i][1] for a in intervals[:i-1])}
        actual_adj={int(z['current_id'].split('-')[-1]) for z in res['issues'] if z['type']=='definite_chronological_inversion'}
        actual_non={int(z['later_id'].split('-')[-1]) for z in res['issues'] if z['type']=='nonadjacent_chronological_inversion'}
        witnesses=all((int(z['earlier_id'].split('-')[-1]) < int(z['later_id'].split('-')[-1])-1 and intervals[int(z['earlier_id'].split('-')[-1])-1][0]>intervals[int(z['later_id'].split('-')[-1])-1][1]) for z in res['issues'] if z['type']=='nonadjacent_chronological_inversion')
        pairs=list(itertools.combinations(intervals,2));adj=list(zip(intervals[:-1],intervals[1:]))
        counts=res['counts']
        expect={'temporally_ambiguous_adjacent_pairs':sum(overlap(a,b) and not tie(a,b) for a,b in adj),'identical_timestamp_adjacent_pairs':sum(tie(a,b) for a,b in adj),'overlapping_all_record_pairs_including_ties':sum(overlap(a,b) for a,b in pairs),'identical_timestamp_all_record_pairs':sum(tie(a,b) for a,b in pairs)}
        if actual_adj!=expected_adj or actual_non!=expected_non or not witnesses or any(counts.get(k)!=v for k,v in expect.items()):mismatch.append(k)
    report['independent_time_oracle']={'seed':seed,'count':1200,'mismatches':mismatch,'passed':not mismatch}
print(json.dumps(report,ensure_ascii=False,indent=2))
