#!/usr/bin/env python3
"""dupefiles - Find duplicate files by hash. Zero deps."""
import sys,os,hashlib,collections
def fhash(p):return hashlib.md5(open(p,'rb').read()).hexdigest()
def main():
    paths=sys.argv[1:] or ['.']
    hashes=collections.defaultdict(list)
    for p in paths:
        for r,_,fs in os.walk(p):
            for f in fs:
                fp=os.path.join(r,f)
                try:hashes[fhash(fp)].append(fp)
                except:pass
    dupes={(h,fs) for h,fs in hashes.items() if len(fs)>1}
    if not dupes:print('No duplicates found');return
    total=0
    for h,fs in sorted(dupes):
        sz=os.path.getsize(fs[0]);total+=sz*(len(fs)-1)
        print(f'\n[{h[:8]}] {sz:,} bytes × {len(fs)}:')
        for f in fs:print(f'  {f}')
    print(f'\nWasted: {total:,} bytes in {sum(len(fs)-1 for _,fs in dupes)} duplicates')
if __name__=='__main__':main()
