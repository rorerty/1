import re, pathlib

BASE = pathlib.Path('/workspace/work/ghp')

COMMON = """
<style id="paper-theme">
  /* ——— paper: editorial minimal ——— */
  html[data-theme="paper"]{
    --bg:#FFFFFF; --win:#FFFFFF; --bar:#FFFFFF; --ink:#1D1C1A; --muted:#8B867C; --line:#E8E6E1;
    --accent:#2B2926; --accent2:#CFC8BA; --btn:#232120; --soft:#F3F1EA; --shadow:none;
    --warn:#A2673F; --q1:#8C9A88; --q2:#C6CEBD; --q3:#C9AC82; --q4:#B6B2A9;
  }
  html[data-theme="paper"],html[data-theme="paper"] body{background:#FFFFFF}
  html[data-theme="paper"] body{padding:0}
  html[data-theme="paper"] .win{border:1px solid #E8E6E1; border-radius:4px; box-shadow:none; background:#FFFFFF}
  html[data-theme="paper"] .win::after{display:none}
  html[data-theme="paper"] .bar{background:#FFFFFF; border-bottom:1px solid #E8E6E1; height:32px; flex:0 0 32px; padding:0 16px; gap:0}
  html[data-theme="paper"] .lights{display:none !important}
  html[data-theme="paper"] .ttl{
    font-family:ui-monospace,SFMono-Regular,Menlo,"Courier New",monospace;
    font-size:9.5px; font-weight:500; letter-spacing:.18em; text-transform:uppercase;
    color:#8B867C; opacity:1; max-width:66%;
  }
  html[data-theme="paper"] .clock,
  html[data-theme="paper"] .stamp,
  html[data-theme="paper"] .todaybadge,
  html[data-theme="paper"] .tz,
  html[data-theme="paper"] .date,
  html[data-theme="paper"] .prog .pct{
    font-family:ui-monospace,SFMono-Regular,Menlo,"Courier New",monospace;
    font-size:9.5px; letter-spacing:.08em; color:#B3ADA3; font-variant-numeric:tabular-nums;
  }
  html[data-theme="paper"] .track{background:#EFEDE7; border-radius:0; height:2px}
  html[data-theme="paper"] .fill{background:#2B2926; border-radius:0}
</style>
"""

EXTRA = {
 'dday.html': """
  html[data-theme="paper"] main{padding:20px 18px 18px}
  html[data-theme="paper"] .kicker{
    font-family:ui-monospace,SFMono-Regular,Menlo,"Courier New",monospace;
    font-size:9px; font-weight:500; letter-spacing:.22em; color:#A29C92;
  }
  html[data-theme="paper"] .kicker::before{width:18px; height:1px; border-radius:0; background:#1D1C1A; opacity:.32}
  html[data-theme="paper"] .big .pre{
    font-family:"Iowan Old Style",Palatino,Georgia,"Times New Roman",serif;
    font-weight:400; font-size:clamp(17px,4.2vw,26px); color:#8B867C; letter-spacing:-.01em;
  }
  html[data-theme="paper"] .big .num{
    font-family:"Iowan Old Style",Palatino,Georgia,"Times New Roman",serif;
    font-weight:400; letter-spacing:-.02em; color:#1D1C1A;
  }
  html[data-theme="paper"] .big .num.hot{color:#A2673F}
  html[data-theme="paper"] .target{font-size:12px; color:#8B867C}
  html[data-theme="paper"] .target b{font-weight:500; color:#3A3833}
  html[data-theme="paper"] .ptop{font-size:11px; color:#8B867C}
  html[data-theme="paper"] .ptop b{font-size:12px; font-weight:500; color:#1D1C1A}
  html[data-theme="paper"] .pbot{font-size:10px; color:#B3ADA3; letter-spacing:.02em}
  html[data-theme="paper"] .chip{background:transparent; border-top:1px solid #E8E6E1; border-radius:0; padding:8px 0 0; gap:3px}
  html[data-theme="paper"] .chip span{font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:8.5px; letter-spacing:.12em; text-transform:uppercase; color:#A9A399}
  html[data-theme="paper"] .chip b{font-family:"Iowan Old Style",Palatino,Georgia,serif; font-weight:400; font-size:15px; color:#1D1C1A}
""",
 'gauge.html': """
  html[data-theme="paper"] main{padding:18px 16px}
  html[data-theme="paper"] .rbg{stroke:#EFEDE7; stroke-width:5}
  html[data-theme="paper"] .rfg{stroke:#2B2926; stroke-width:5}
  html[data-theme="paper"] .pct{
    font-family:"Iowan Old Style",Palatino,Georgia,"Times New Roman",serif;
    font-weight:400; letter-spacing:-.02em; color:#1D1C1A;
  }
  html[data-theme="paper"] .pct small{font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:11px; font-weight:400; color:#A9A399; letter-spacing:0}
  html[data-theme="paper"] .caplbl{font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:8.5px; letter-spacing:.16em; color:#A9A399}
  html[data-theme="paper"] .label{font-size:12.5px; color:#3A3833; letter-spacing:-.01em}
  html[data-theme="paper"] .nums{color:#8B867C}
  html[data-theme="paper"] .cur,html[data-theme="paper"] .goal{
    font-family:"Iowan Old Style",Palatino,Georgia,serif; font-weight:400; color:#1D1C1A;
  }
  html[data-theme="paper"] .nums .of{color:#C9C3B9}
  html[data-theme="paper"] .foot{font-size:10px; color:#A9A399; letter-spacing:.02em}
""",
 'pomodoro.html': """
  html[data-theme="paper"] main{padding:16px 16px 14px}
  html[data-theme="paper"] .rbg{stroke:#EFEDE7; stroke-width:5}
  html[data-theme="paper"] .rfg{stroke:#2B2926; stroke-width:5}
  html[data-theme="paper"] .time{
    font-family:ui-monospace,SFMono-Regular,Menlo,"Courier New",monospace;
    font-weight:400; letter-spacing:-.01em; color:#1D1C1A;
  }
  html[data-theme="paper"] .modelbl{font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:9px; letter-spacing:.14em; color:#A9A399}
  html[data-theme="paper"] .m{
    border:0; border-bottom:1px solid transparent; border-radius:0; padding:5px 2px; margin-right:10px;
    font-size:11px; color:#A9A399; letter-spacing:.02em;
  }
  html[data-theme="paper"] .m:hover{color:#1D1C1A; border-color:transparent}
  html[data-theme="paper"] .m.active{background:transparent; color:#1D1C1A; border-bottom-color:#1D1C1A; font-weight:500}
  html[data-theme="paper"] .primary{
    background:#232120; color:#FFFFFF; border-radius:2px; font-weight:500; letter-spacing:.04em;
  }
  html[data-theme="paper"] .primary.pause{background:transparent; color:#1D1C1A; border:1px solid #1D1C1A; box-shadow:none}
  html[data-theme="paper"] .ghost{border:1px solid #E8E6E1; border-radius:2px; color:#8B867C}
  html[data-theme="paper"] .ghost:hover{border-color:#C9C3B9; color:#1D1C1A}
  html[data-theme="paper"] .stats{color:#A9A399; font-size:10px}
  html[data-theme="paper"] .stats b{font-family:"Iowan Old Style",Palatino,Georgia,serif; font-weight:400; font-size:13px; color:#1D1C1A}
  html[data-theme="paper"] .dots i{background:#E3DFD7}
  html[data-theme="paper"] .dots i.on{background:#2B2926}
""",
 'matrix.html': """
  html[data-theme="paper"] .prog .track{height:2px; width:72px; border-radius:0; background:#EFEDE7}
  html[data-theme="paper"] .prog .fill{background:#2B2926; border-radius:0}
  html[data-theme="paper"] .addrow{background:#FFFFFF; border-bottom:1px solid #E8E6E1; padding:9px 12px}
  html[data-theme="paper"] .addrow input{
    border:0; border-bottom:1px solid #E8E6E1; border-radius:0; background:transparent;
    font-size:12px; padding:5px 2px; letter-spacing:-.01em;
  }
  html[data-theme="paper"] .addrow input:focus{border-color:#1D1C1A; box-shadow:none}
  html[data-theme="paper"] .seg button{
    width:20px; height:22px; border-radius:0; border:0; border-bottom:1px solid transparent;
    font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:10px; font-weight:400; color:#B3ADA3;
  }
  html[data-theme="paper"] .seg button.on{color:#1D1C1A; border-bottom-color:#1D1C1A; background:transparent}
  html[data-theme="paper"] .seg button[data-q].on{background:transparent}
  html[data-theme="paper"] .grid{gap:8px; padding:10px 12px 12px}
  html[data-theme="paper"] .quad{background:#FCFBF8; border:1px solid #E8E6E1; border-radius:3px}
  html[data-theme="paper"] .quad.over{border-color:#C9C3B9; background:#F8F6F1}
  html[data-theme="paper"] .qhead{padding:7px 9px 4px}
  html[data-theme="paper"] .dot{width:5px; height:5px; border-radius:1px}
  html[data-theme="paper"] .qname{font-size:10.5px; font-weight:500; letter-spacing:.02em; color:#3A3833}
  html[data-theme="paper"] .qsub{font-size:9px; color:#B3ADA3; letter-spacing:.02em}
  html[data-theme="paper"] .qcount{font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:9px; color:#B3ADA3}
  html[data-theme="paper"] .item{background:#FFFFFF; border:1px solid #EFECE6; border-radius:2px; font-size:11px}
  html[data-theme="paper"] .item input[type=checkbox]{border-radius:1px; border:1px solid #C9C3B9}
  html[data-theme="paper"] .item input[type=checkbox]:checked{background:#2B2926; border-color:#2B2926}
  html[data-theme="paper"] .empty{font-size:9.5px; color:#C0BAB0}
""",
 'clock-quote.html': """
  html[data-theme="paper"] main{padding:16px 16px 14px}
  html[data-theme="paper"] .d{
    font-family:"Iowan Old Style",Palatino,Georgia,"Times New Roman",serif;
    font-weight:400; letter-spacing:-.02em; color:#1D1C1A;
  }
  html[data-theme="paper"] .colon{color:#C9C3B9}
  html[data-theme="paper"] .below b{font-weight:500; color:#3A3833; font-size:11px; letter-spacing:.02em}
  html[data-theme="paper"] .secs{font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:9px; color:#B3ADA3; letter-spacing:.08em}
  html[data-theme="paper"] .qlbl{font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:8.5px; letter-spacing:.18em; color:#A9A399}
  html[data-theme="paper"] .qtext{
    font-family:"Nanum Myeongjo","Noto Serif KR",Batang,"Iowan Old Style",Georgia,serif;
    font-weight:400; color:#26241F; letter-spacing:-.01em;
  }
  html[data-theme="paper"] .qtext:empty:before{color:#C0BAB0}
  html[data-theme="paper"] .qfoot{font-size:9px; color:#C0BAB0; letter-spacing:.04em}
""",
}

for name, extra in EXTRA.items():
    p = BASE / name
    s = p.read_text(encoding='utf-8')
    if 'id="paper-theme"' in s:
        continue
    # 1. theme alias: sage -> paper
    old = "document.documentElement.setAttribute('data-theme', THEMES.indexOf(theme) >= 0 ? theme : 'cream');"
    new = ("if(theme === 'sage') theme = 'paper';\n"
           "  if(THEMES.indexOf('paper') < 0) THEMES.push('paper');\n"
           "  document.documentElement.setAttribute('data-theme', THEMES.indexOf(theme) >= 0 ? theme : 'cream');")
    assert old in s, name
    s = s.replace(old, new, 1)
    # 2. drop the mac traffic lights
    s = re.sub(r'\n\s*<div class="lights">.*?</div>', '', s, count=1)
    # 3. append paper style block
    block = (COMMON + "<style>\n" + extra + "</style>\n").replace(
        '</style>\n', '</style>\n', 1)
    # insert both style tags before </head>
    s = s.replace('</style>\n</head>', '</style>\n' + COMMON + '<style>' + extra + '</style>\n</head>', 1)
    p.write_text(s, encoding='utf-8')
    print('patched', name)
