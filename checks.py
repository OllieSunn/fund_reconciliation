from collections import defaultdict

def group_rows(rows):
    groups=defaultdict(list)
    ids=set()
    for row in rows:
        key,p,c,v=[row[k].strip() for k in ('id','parent','item','gbp')]
        if not key or not p or not c or key in ids or not v.isdecimal():
            raise ValueError('Bad source row or duplicate ID')
        ids.add(key)
        groups[p].append((key,c,int(v)))
    if not ids:
        raise ValueError("No holdings")
    return groups

def reconcile(rows,control=100000):
    groups=group_rows(rows)
    seen=set()
    results=[]
    def visit(node,expected,source):
        if node in seen:
            raise ValueError('Cycle or repeated fund')
        seen.add(node)
        children=groups[node]
        total=sum(v for _,_,v in children)
        results.append((node,source,expected,total,total-expected,','.join(k for k,_,_ in children)))
        for k,c,v in children:
            if c in groups:
                visit(c,v,k)
    visit('ROOT',control,'NAV')
    if seen!=set(groups):
        raise ValueError('Unreachable group or empty file')
    return results

