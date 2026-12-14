import hashlib
import os
import re
import subprocess
import sys
folder = sys.argv[1]
def psql(sql):
  out = subprocess.run(["psql", "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1", "-c", sql], capture_output=True, text=True)
  if out.returncode !=0:
    print(out.stderr.strip())
    sys.exit(1)
  return out.stdout.strip()
files = sorted(f for f in os.listdir(folder) if re.match(r"\d{3}_.+\.sql$",f))
numbers = [int(f[:3]) for f in files]
for n in sorted(set(numbers)):
  if numbers.count(n) > 1:
    print(f"migration number {n:03d} is used twice")
    sys.exit(1)
for want, got in enumerate(numbers, start=1):
  if want != got:
    print(f"migration {want:03d} is missing")
    sys.exit(1)
psql("create table if not exists schema_migrations (name text primary key, checksum text not null)")
done = dict(line.split("|") for line in psql("select name, checksum from schema_migrations").splitlines())
applied = skipped = 0
for f in files:
  sql = open(os.path.join(folder, f)).read()
  digest = hashlib.sha256(sql.encode()).hexdigest()
  if f in done:
    if done[f] != digest:
      print(f"{f} was changed after it was applied")
      sys.exit(1)
    skipped +=1
    continue
  psql(sql)
  psql(f"insert into schema_migrations values ('{f}', '{digest}')")
  applied +=1
  print(f"applied {f}")
print(f"applied {applied}, skipped {skipped}")
  
  
