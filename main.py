import os

CODE = """import fs from 'fs';
import path from 'path';
const f=fs.readdirSync('/input')[0],id=path.parse(f).name;
const s=fs.readFileSync('/input/'+f,'utf8');
const lines=s.split('\\n');
if(lines.at(-1)==='')lines.pop();
const[h,...rows]=lines,seen=new Set(),out=[h??''];
for(const r of rows)if(seen.size<seen.add(r).size)out.push(r);
fs.mkdirSync('/output',{recursive:true});
fs.writeFileSync(`/output/${id}.out`,out.join('\\n')+'\\n');
"""

if __name__ == "__main__":
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CODE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CODE)
