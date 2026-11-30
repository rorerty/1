#!/usr/bin/env python3
"""Append an editorial-minimal stylesheet for the navy (tpl2) and emerald (tpl3)
widget themes: no fake macOS traffic lights, 1px hairlines, flat corners,
mono numerals. Idempotent: rewrites the <style id="editorial-theme"> block."""
import re, pathlib

FILES = ["dday.html", "gauge.html", "pomodoro.html", "clock-quote.html", "matrix.html"]

MONO = "ui-monospace,SFMono-Regular,Menlo,'Courier New',monospace"
SERIF = "'Iowan Old Style',Palatino,Georgia,'Times New Roman',serif"


def block(name, dark: bool):
    if dark:
        vars_ = """    --bg:#0B0F14; --win:#0F141B; --bar:#0F141B; --ink:#ECE9E3; --muted:#868D97; --line:#242A33;
    --accent:#A9BCD2; --accent2:#5D7690; --btn:#ECE9E3; --soft:#151B23; --shadow:none;
    --warn:#C59C74; --q1:#A9BCD2; --q2:#6C8299; --q3:#C2B49B; --q4:#5A6572;"""
        barcol = "#0F141B"
        ttlcol = "#757C86"
        hairl = "#242A33"
        trackbg = "#242A33"
        dim = "#5F6670"
        dim2 = "#7E858F"
        accent = "#A9BCD2"
        ink = "#ECE9E3"
        quad_bg = "#0D1219"
        quad_line = "#242A33"
        item_bg = "#121822"
        item_line = "#20262F"
    else:
        vars_ = """    --bg:#FFFFFF; --win:#FFFFFF; --bar:#FFFFFF; --ink:#14181A; --muted:#8A908C; --line:#E3E5E2;
    --accent:#1B4332; --accent2:#6B9080; --btn:#1B4332; --soft:#F4F6F3; --shadow:none;
    --warn:#9E5B33; --q1:#1B4332; --q2:#52796F; --q3:#A8A29A; --q4:#C6C9C5;"""
        barcol = "#FFFFFF"
        ttlcol = "#8A908C"
        hairl = "#E3E5E2"
        trackbg = "#E3E5E2"
        dim = "#A3A9A5"
        dim2 = "#8A908C"
        accent = "#1B4332"
        ink = "#14181A"
        quad_bg = "#FCFDFC"
        quad_line = "#E3E5E2"
        item_bg = "#FFFFFF"
        item_line = "#EDEFEC"

    t = f"html[data-theme=\"{name}\"]"
    return f"""<style id="editorial-theme">
  /* ——— {name}: editorial hairline minimal ——— */
  {t}{{
{vars_}
  }}
  {t},{t} body{{background:{"#0B0F14" if dark else "#FFFFFF"}}}
  {t} body{{padding:0; font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard","Noto Sans KR",system-ui,sans-serif}}
  {t} .win{{border:1px solid {hairl}; border-radius:3px; box-shadow:none; background:var(--win)}}
  {t} .win::after{{display:none}}
  {t} .bar{{background:{barcol}; border-bottom:1px solid {hairl}; height:30px; flex:0 0 30px; padding:0 14px; gap:10px}}
  {t} .lights{{display:none !important}}
  {t} .ttl{{font-family:{MONO}; font-size:9px; font-weight:500; letter-spacing:.2em;
    text-transform:uppercase; color:{ttlcol}; opacity:1; max-width:64%}}
  {t} .clock,{t} .stamp,{t} .todaybadge,{t} .tz,{t} .date,{t} .pct,{t} .secs,{t} .qlbl,
  {t} .caplbl,{t} .modelbl,{t} .qcount,{t} .prog .pct{{
    font-family:{MONO}; font-size:9px; letter-spacing:.1em; color:{dim};
    font-variant-numeric:tabular-nums; text-transform:none;
  }}
  {t} .prog .track{{height:2px; border-radius:0; background:{trackbg}}}
  {t} .prog .fill,{t} .fill{{background:{accent}; border-radius:0}}
  {t} .track{{height:2px; border-radius:0; background:{trackbg}}}
  {t} .kicker{{font-family:{MONO}; font-size:9px; font-weight:500; letter-spacing:.22em; color:{dim2}}}
  {t} .kicker::before{{width:16px; height:1px; border-radius:0; background:{accent}; opacity:.55}}
  {t} .big .num{{font-family:{MONO}; font-weight:300; letter-spacing:-.03em; color:{ink}; font-variant-numeric:tabular-nums}}
  {t} .big .pre{{font-family:{MONO}; font-weight:400; font-size:clamp(15px,3.6vw,22px); letter-spacing:.02em; color:{dim2}}}
  {t} .big .num.hot{{color:{accent}}}
  {t} .target,{t} .ptop,{t} .pbot,{t} .foot,{t} .stats,{t} .label,{t} .nums{{letter-spacing:-.01em}}
  {t} .target{{font-size:11.5px; color:{dim2}}}
  {t} .target b{{font-weight:600; color:{ink}}}
  {t} .ptop{{font-size:11px; color:{dim2}}}
  {t} .ptop b{{font-family:{MONO}; font-size:11.5px; font-weight:500; color:{ink}; letter-spacing:0}}
  {t} .pbot{{font-family:{MONO}; font-size:9px; color:{dim}; letter-spacing:.06em}}
  {t} .chip{{background:transparent; border-top:1px solid {hairl}; border-radius:0; padding:8px 0 0}}
  {t} .chip span{{font-family:{MONO}; font-size:8px; letter-spacing:.14em; text-transform:uppercase; color:{dim}}}
  {t} .chip b{{font-family:{MONO}; font-weight:500; font-size:14px; letter-spacing:-.02em; color:{ink}}}
  {t} .rbg{{stroke:{trackbg}; stroke-width:4}}
  {t} .rfg{{stroke:{accent}; stroke-width:4}}
  {t} .pct{{font-family:{MONO}; font-weight:300; letter-spacing:-.03em; color:{ink}}}
  {t} .pct small{{font-family:{MONO}; font-size:10px; font-weight:400; color:{dim}; letter-spacing:0}}
  {t} .time{{font-family:{MONO}; font-weight:300; letter-spacing:-.02em; color:{ink}; font-variant-numeric:tabular-nums}}
  {t} .m{{border:0; border-bottom:1px solid transparent; border-radius:0; padding:4px 2px; margin-right:10px;
    font-size:10.5px; color:{dim}; letter-spacing:.04em; background:transparent}}
  {t} .m:hover{{color:{ink}; border-color:transparent}}
  {t} .m.active{{background:transparent; color:{ink}; border-bottom-color:{accent}; font-weight:500}}
  {t} .primary{{background:var(--btn); color:{"#0B0F14" if dark else "#FFFFFF"}; border-radius:2px;
    font-weight:500; letter-spacing:.05em; box-shadow:none}}
  {t} .primary.pause{{background:transparent; color:{ink}; border:1px solid {hairl}; box-shadow:none}}
  {t} .ghost{{border:1px solid {hairl}; border-radius:2px; color:{dim2}; background:transparent}}
  {t} .ghost:hover{{border-color:{dim}; color:{ink}}}
  {t} .dots i{{background:{trackbg}; border-radius:1px}}
  {t} .dots i.on{{background:{accent}}}
  {t} .d{{font-family:{MONO}; font-weight:300; letter-spacing:-.02em; color:{ink}; font-variant-numeric:tabular-nums}}
  {t} .colon{{color:{dim}; opacity:.5}}
  {t} .below b{{font-weight:500; color:{ink}; font-size:11px; letter-spacing:.02em}}
  {t} .qtext{{font-family:"Nanum Myeongjo","Noto Serif KR",Batang,{SERIF}; font-weight:400; color:{ink}; letter-spacing:-.01em}}
  {t} .qtext:empty:before{{color:{dim}}}
  {t} .qfoot{{font-size:9px; color:{dim}; letter-spacing:.05em}}
  {t} .addrow{{background:transparent; border-bottom:1px solid {hairl}; padding:9px 12px}}
  {t} .addrow input{{border:0; border-bottom:1px solid {hairl}; border-radius:0; background:transparent;
    color:{ink}; font-size:11.5px; padding:5px 2px; letter-spacing:-.01em}}
  {t} .addrow input::placeholder{{color:{dim}}}
  {t} .addrow input:focus{{border-color:{accent}; box-shadow:none}}
  {t} .seg button{{width:20px; height:22px; border-radius:0; border:0; border-bottom:1px solid transparent;
    font-family:{MONO}; font-size:10px; font-weight:400; color:{dim}; background:transparent}}
  {t} .seg button.on{{color:{accent}; border-bottom-color:{accent}; background:transparent}}
  {t} .seg button[data-q].on{{background:transparent}}
  {t} .grid{{gap:8px; padding:10px 12px 12px}}
  {t} .quad{{background:{quad_bg}; border:1px solid {quad_line}; border-radius:2px}}
  {t} .quad.over{{border-color:{dim}; background:var(--soft)}}
  {t} .qhead{{padding:7px 9px 4px; border-bottom:1px solid {quad_line}}}
  {t} .dot{{width:4px; height:4px; border-radius:1px}}
  {t} .qname{{font-size:10px; font-weight:600; letter-spacing:.06em; color:{ink}}}
  {t} .qsub{{font-family:{MONO}; font-size:8px; color:{dim}; letter-spacing:.08em}}
  {t} .item{{background:{item_bg}; border:1px solid {item_line}; border-radius:2px; font-size:10.5px; color:{ink}}}
  {t} .item input[type=checkbox]{{border-radius:1px; border:1px solid {dim}}}
  {t} .item input[type=checkbox]:checked{{background:{accent}; border-color:{accent}}}
  {t} .empty{{font-family:{MONO}; font-size:9px; color:{dim}; letter-spacing:.04em}}
</style>
"""


NAVY = block("navy", dark=True)
EMERALD = block("emerald", dark=False)

for fn in FILES:
    p = pathlib.Path(fn)
    html = p.read_text(encoding="utf-8")
    html = re.sub(r'<style id="editorial-theme">.*?</style>\s*', "", html, flags=re.S)
    html = html.replace("</head>", NAVY + EMERALD + "</head>", 1)
    p.write_text(html, encoding="utf-8")
    print("patched", fn)
