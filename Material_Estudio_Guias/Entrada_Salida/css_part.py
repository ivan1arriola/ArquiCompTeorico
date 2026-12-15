CSS = '''
@page { size: A4; }
body { font-family: "Liberation Sans", "DejaVu Sans", sans-serif; font-size: 10pt; color: #1d2433; line-height: 1.42; }
h1 { font-size: 40pt; margin: 10px 0 4px; color: #223a5e; }
h2 { font-size: 15pt; color: #223a5e; border-bottom: 2px solid #223a5e; padding-bottom: 3px; margin: 22px 0 10px; break-after: avoid; }
h2 .num { display: inline-block; background: #223a5e; color: #fff; border-radius: 4px; padding: 0 7px; margin-right: 8px; font-size: 12pt; }
h3 { font-size: 11pt; color: #2a5a8a; margin: 14px 0 6px; break-after: avoid; }
p { margin: 6px 0; text-align: justify; }
.cap { font-size: 8.5pt; color: #556; font-style: italic; margin: 2px 0 10px; text-align: left; }
.cover { padding-top: 60px; }
.kick { font-size: 10pt; letter-spacing: 2px; color: #667; }
.sub { font-size: 14pt; color: #2a5a8a; margin-bottom: 18px; }
.cv { font-size: 10.5pt; margin-bottom: 20px; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 10px; break-inside: avoid; }
table.t th { background: #223a5e; color: #fff; text-align: left; padding: 5px 7px; font-size: 9pt; }
table.t td { border-bottom: 1px solid #d5dbe5; padding: 5px 7px; vertical-align: top; }
table.t tr:nth-child(even) td { background: #f4f7fb; }
table.small { font-size: 8.8pt; }
table.pg { width: auto; font-size: 8.6pt; }
table.pg th { background: #eef1f6; color: #334; padding: 3px 0; width: 30px; text-align: center; border: 1px solid #ccd; }
table.pg th.lab, table.pg td.lab { width: auto; min-width: 70px; text-align: left; padding: 3px 7px; font-weight: bold; background: #eef1f6; font-family: "DejaVu Sans Mono", monospace; font-size: 8.4pt; color: #223a5e; }
table.pg td { border: 1px solid #dde; height: 20px; text-align: center; font-weight: bold; color: #fff; padding: 0 2px; }
.sf { background: #3b6ea5; } .sd { background: #2a8a7f; } .sr { background: #7a5aa8; } .se { background: #c8682a; }
.sw { background: #2a7a3a; } .sm { background: #b8862b; } .sb { background: #c9ccd3 !important; color: #445 !important; } .sx { background: #b33 !important; }
td.hl, .chip.hl { outline: 3px solid #e02020; outline-offset: -3px; }
.chip { display: inline-block; color: #fff; font-weight: bold; padding: 0 5px; border-radius: 3px; font-size: 8.5pt; }
.chip.hl { color: #b33; background: #fff; }
.box { border-left: 5px solid #2a5a8a; background: #f1f5fb; padding: 7px 11px; margin: 10px 0; break-inside: avoid; }
.box .bt { font-weight: bold; color: #223a5e; margin-bottom: 2px; }
.box.warn { border-color: #c8682a; background: #fdf4ec; } .box.warn .bt { color: #9a4a12; }
.box.key { border-color: #2a7a3a; background: #eef7ef; } .box.key .bt { color: #1f5a2a; }
.box.note { border-color: #888; background: #f5f5f5; }
.box.q { border-color: #223a5e; background: #eef1f6; }
pre.code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.6pt; background: #1f2633; color: #e6e9ef; padding: 8px 11px; border-radius: 5px; break-inside: avoid; white-space: pre; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.8pt; background: #eef1f6; padding: 0 3px; }
svg.fig { width: 100%; max-height: 240px; margin: 6px 0 0; break-inside: avoid; }
svg .ax { font-size: 10px; fill: #556; } svg .lb { font-size: 12px; font-weight: bold; fill: #223a5e; }
svg .in { font-size: 13px; font-weight: bold; fill: #fff; } svg .sm { font-size: 10.5px; } svg .tiny { font-size: 7.5px; }
.bad { color: #b33; }
.pb { break-after: page; }
'''

