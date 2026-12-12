import commons, sys, json, time
out = {}
for line in open(sys.argv[1]):
    kind, q = line.strip().split('|', 1)
    try: out[f'{kind}|{q}'] = commons.search_kind(q, 'video' if kind == 'v' else 'bitmap', 6)
    except Exception as e: out[f'{kind}|{q}'] = str(e)
    print(kind, q, len(out[f'{kind}|{q}']), flush=True); time.sleep(1)
    json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
print('DONE')
