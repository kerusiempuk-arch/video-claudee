# tajuk putih atas baju hitam (video ini sahaja): tambah CSS pada output build, bukan pada style
import sys; HF=sys.argv[1]   # guna: python3 -I tajuk_putih.py <work_dir hf> — selepas build.py, sebelum render
for f,sel in (("hook","#hk-title, #hk-title *:not(.dot), .kick"),("cta","#ct-title, #ct-title *:not(.dot)")):
    p=f"{HF}/compositions/{f}.html"; s=open(p).read()
    css=f"\n    {sel} {{ color: #fff !important; text-shadow: 0 4px 18px rgba(0,0,0,.65), 0 0 4px rgba(0,0,0,.6); }}\n"
    i=s.rindex("</style>"); open(p,"w").write(s[:i]+css+s[i:])
