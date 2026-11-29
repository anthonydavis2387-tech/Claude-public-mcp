"""Put the CNN Fear & Greed card at the top of the dashboard's Market Movers & Sentiment section.

Usage:
  python3 install_fear_greed.py page.html out.html
  python3 install_fear_greed.py page.html out.html --value 16 --date 2026-11-27 \
      --source-name "Benzinga" --source-url https://www.benzinga.com/...

CNN does not allow automated reads of its index (its page and data feed refuse scripts), so this card never
scrapes it. It always links straight to CNN's page. A number is shown only when the run found it published
for that trading day by a named source, passed with --value/--date/--source-*. Without one, the card shows
CNN's scale and the link, and says no verified reading was found, rather than guessing.
The rating word comes from CNN's own bands, so it always matches the number.
Running it again replaces the earlier card.
"""
import html, re, sys

CNN_URL = 'https://www.cnn.com/markets/fear-and-greed'
BANDS = [(0, 24, 'Extreme Fear', 'efear'), (25, 44, 'Fear', 'fear'), (45, 55, 'Neutral', 'neu'),
         (56, 75, 'Greed', 'greed'), (76, 100, 'Extreme Greed', 'egreed')]
BLOCK = re.compile(r'<style id="fear-greed-css">.*?</style>\s*<div class="fg-card" id="fear-greed">.*?</div><!--/fear-greed-->', re.S)

CSS = """<style id="fear-greed-css">
  /* CNN Fear & Greed card: reading (only when a dated, named source published it), CNN's scale, and the direct link */
  .fg-card { border: 1px solid var(--line-strong); background: var(--surface); padding: 14px 18px; margin: 0 0 16px; display: grid; gap: 10px; }
  .fg-top { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 6px 16px; }
  .fg-k { font-family: 'Source Sans 3', sans-serif; font-size: 10.5px; font-weight: 700; text-transform: uppercase; letter-spacing: .12em; color: var(--accent); }
  .fg-link { font-family: 'Source Sans 3', sans-serif; font-size: 14px; font-weight: 700; text-decoration: none; color: var(--accent);
    border: 1px solid var(--accent); border-radius: 999px; padding: 4px 12px; white-space: nowrap; }
  .fg-link:hover { background: var(--accent); color: var(--accent-ink); }
  .fg-read { display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 12px; }
  .fg-n { font-family: 'Playfair Display', serif; font-size: 34px; font-weight: 800; line-height: 1; }
  .fg-word { font-family: 'Source Sans 3', sans-serif; font-size: 16px; font-weight: 700; }
  .fg-src { font-family: 'Source Sans 3', sans-serif; font-size: 12.5px; color: var(--ink-faint); }
  .fg-none { font-size: 14px; line-height: 1.55; color: var(--ink-soft); margin: 0; }
  .fg-efear, .fg-fear { color: var(--red); } .fg-neu { color: var(--amber); } .fg-greed, .fg-egreed { color: var(--green); }
  .fg-scale { position: relative; display: grid; grid-template-columns: 25fr 20fr 11fr 20fr 25fr; gap: 2px; padding-top: 12px; }
  .fg-scale span { font-family: 'Source Sans 3', sans-serif; font-size: 10.5px; font-weight: 700; text-align: center; padding: 5px 2px; line-height: 1.2; }
  .fg-scale .b1 { background: var(--red-bg); color: var(--red); } .fg-scale .b2 { background: var(--red-bg); color: var(--red); opacity: .8; }
  .fg-scale .b3 { background: var(--amber-bg); color: var(--amber); }
  .fg-scale .b4 { background: var(--green-bg); color: var(--green); opacity: .8; } .fg-scale .b5 { background: var(--green-bg); color: var(--green); }
  .fg-scale small { display: block; font-weight: 400; opacity: .85; }
  .fg-mark { position: absolute; top: 0; width: 0; height: 0; border-left: 7px solid transparent; border-right: 7px solid transparent;
    border-top: 10px solid var(--ink); transform: translateX(-7px); }
  .fg-note { font-family: 'Source Sans 3', sans-serif; font-size: 12px; color: var(--ink-faint); line-height: 1.5; margin: 0; }
</style>"""


def band(v):
    return next(b for b in BANDS if b[0] <= v <= b[1])


def card(value=None, date=None, source_name=None, source_url=None):
    if value is not None:
        lo, hi, word, cls = band(value)
        read = (f'<div class="fg-read"><span class="fg-n fg-{cls}">{value}</span><span class="fg-word fg-{cls}">{word}</span>'
                f'<span class="fg-src">CNN reading for {html.escape(date)}, as published by '
                f'<a href="{html.escape(source_url)}" target="_blank" rel="noopener">{html.escape(source_name)} &#8599;</a>; '
                f'check the live number on CNN.</span></div>')
        mark = f'<i class="fg-mark" style="left:{value}%" aria-hidden="true"></i>'
    else:
        read = ('<p class="fg-none">No verified reading for this edition. CNN does not let scripts read its index, and we only '
                'show a number when a named source published it for this trading day. Open CNN for the live reading.</p>')
        mark = ''
    scale = ''.join(f'<span class="b{i + 1}">{w}<small>{lo}&ndash;{hi}</small></span>' for i, (lo, hi, w, _) in enumerate(BANDS))
    return (CSS + '\n<div class="fg-card" id="fear-greed">'
            '<div class="fg-top"><span class="fg-k">CNN Fear &amp; Greed Index</span>'
            f'<a class="fg-link" href="{CNN_URL}" target="_blank" rel="noopener">Open on CNN &#8599;</a></div>'
            f'{read}<div class="fg-scale" role="img" aria-label="CNN scale: 0 to 24 Extreme Fear, 25 to 44 Fear, 45 to 55 Neutral, '
            f'56 to 75 Greed, 76 to 100 Extreme Greed">{mark}{scale}</div>'
            '<p class="fg-note">CNN blends seven market signals (stock momentum, new highs versus new lows, rising versus falling '
            'volume, put/call options, junk-bond demand, the VIX and stocks versus bonds) into one 0&ndash;100 score. '
            'Extreme readings are often read contrarian: extreme fear has tended to come near lows, extreme greed near highs.</p>'
            '</div><!--/fear-greed-->')


def main(a):
    src, out = a[0], a[1]
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    value = opt('--value')
    if value is not None:
        value = int(value)
        if not 0 <= value <= 100:
            raise SystemExit('--value must be 0-100')
        if not (opt('--date') and opt('--source-name') and opt('--source-url')):
            raise SystemExit('a reading needs --date, --source-name and --source-url')
    s = open(src).read()
    block = card(value, opt('--date'), opt('--source-name'), opt('--source-url'))
    if BLOCK.search(s):
        s = BLOCK.sub(lambda _: block, s, count=1)
    else:
        m = re.search(r'(<section id="movers"><div class="section-head">.*?</div>)', s, re.S)
        if not m:
            raise SystemExit('no Market Movers & Sentiment section (id="movers") on the page')
        s = s[:m.end()] + block + s[m.end():]
    open(out, 'w').write(s)
    print('fear & greed card:', f'{value} ({band(value)[2]})' if value is not None else 'link and scale only')


if __name__ == '__main__':
    main(sys.argv[1:])
