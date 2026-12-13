import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
jobs = json.load(open(os.path.join(root, "data", "jobs.json")))
errors = []
for j in jobs:
    d = os.path.join(root, j["path"])
    for f in ("README.md", "prompt.txt"):
        if not os.path.isfile(os.path.join(d, f)):
            errors.append(f"{j['path']}: missing {f}")
    if len(j["routines"]) < 3:
        errors.append(f"{j['path']}: fewer than 3 routines")
    p = open(os.path.join(d, "prompt.txt")).read()
    for must in ("ASK FIRST", "NEVER", "HAND BACK TO ME", "Change nothing until I say go"):
        if must not in p:
            errors.append(f"{j['path']}: prompt missing '{must}'")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"ok: {len(jobs)} jobs")
