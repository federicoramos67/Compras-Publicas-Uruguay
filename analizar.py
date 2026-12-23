"""Aggregate official ARCE OCDS and RUPE snapshots without exporting identifiers."""
import argparse, csv, hashlib, json, re, zipfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def digest(path):
    with path.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def rut_candidate(s):
    m=re.fullmatch(r'R/([0-9]{12})',str(s))
    return m.group(1) if m else None

def read_rupe(path):
    statuses=Counter(); countries=Counter(); dept=Counter(); keys=defaultdict(set)
    with path.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f,delimiter=';')
        for row in reader:
            if None in row or any(v is None for v in row.values()): raise ValueError('CSV malformed')
            status=row['estado_prov'].strip(); country=row['pais_prov'].strip(); department=row['departamento_prov'].strip()
            statuses[status]+=1; countries[country]+=1; dept[department]+=1
            ident=row['identificacion_prov'].strip()
            if country=='URUGUAY' and re.fullmatch(r'[0-9]{12}',ident): keys[ident].add(status)
    return {'records':sum(statuses.values()),'statuses':dict(statuses),'uruguay_records':countries['URUGUAY'],'missing_department':dept['Sin dato'],'department_counts_top5':dict(dept.most_common(5)),'rut_candidates':len(keys),'ambiguous_status_candidates':sum(len(v)>1 for v in keys.values())},keys

def read_arce(path,keys):
    tags=Counter(); kinds=Counter(); monthly=Counter(); ids=set(); ocids=set(); tender_ocids=set(); award_ocids=set(); supplier_ruts=set(); active_supplier_ruts=set(); duplicate=0; outside=0; members=0
    with zipfile.ZipFile(path) as z:
        for n in sorted(z.namelist()):
            if not n.endswith('.json'): continue
            m=re.fullmatch(r'2025/([al])-(\d{2})-2025\.json',n)
            if not m: raise ValueError('Unexpected file in ZIP')
            kind,month=m.groups();members+=1
            with z.open(n) as f: data=json.load(f)
            for r in data['releases']:
                k=(kind,r['id'])
                if k in ids: duplicate+=1;continue
                ids.add(k); kinds[kind]+=1; monthly[month]+=1; ocids.add(r['ocid'])
                if not str(r.get('date','')).startswith('2025'): outside+=1
                for t in r.get('tag',[]): tags[t]+=1
                if 'tender' in r: tender_ocids.add(r['ocid'])
                if 'awards' in r: award_ocids.add(r['ocid'])
                for a in r.get('awards',[]):
                    for supplier in a.get('suppliers',[]):
                        rut=rut_candidate(supplier.get('id'))
                        if rut:
                            supplier_ruts.add(rut)
                            if a.get('status')=='active': active_supplier_ruts.add(rut)
    if members!=24: raise ValueError('Expected 24 monthly JSON files')
    matched=supplier_ruts.intersection(keys)
    return {'json_members':members,'releases':sum(kinds.values()),'packages':dict(kinds),'tags':dict(tags),'monthly_package_counts':dict(sorted(monthly.items())),'duplicate_release_ids_within_kind':duplicate,'date_outside_2025':outside,'distinct_ocids':len(ocids),'ocids_with_tender_data':len(tender_ocids),'ocids_with_award_data':len(award_ocids),'ocids_in_both':len(tender_ocids & award_ocids),'distinct_r_prefix_12_digit_ids':len(supplier_ruts),'distinct_r_prefix_12_digit_ids_in_active_award_releases':len(active_supplier_ruts),'candidate_matches_rupe_nov2026':len(matched),'candidate_not_matched_rupe_nov2026':len(supplier_ruts-matched),'candidate_matches_current_active_status':sum(keys[x]=={'ACTIVO'} for x in matched)}

def run(arce,rupe):
    r,keys=read_rupe(rupe); a=read_arce(arce,keys)
    return {'sources':{'arce':{'file':arce.name,'sha256':digest(arce)},'rupe':{'file':rupe.name,'sha256':digest(rupe)}},'arce':a,'rupe':r}

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--arce',type=Path,required=True);p.add_argument('--rupe',type=Path,required=True);args=p.parse_args()
    result=run(args.arce,args.rupe); output=json.dumps(result,ensure_ascii=False,indent=2)+'\n';(ROOT/'resultados.json').write_text(output,encoding='utf-8');print(output)
