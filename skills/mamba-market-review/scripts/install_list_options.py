"""Make sure every list filter on a page offers the full S&P 500 (added 2026-12-09, when the universe grew from the
S&P 500 Top 100 to all ~503 S&P 500 members).

Usage: python3 install_list_options.py page.html out.html   (dashboard or 10-Point Analyzer; safe to run again)
  - every <select> whose first option is "All lists" gets <option value="sp500">S&P 500</option> right after
    Nasdaq 100 (the dashboard's directory and red-flag filters, the Analyzer's List filter);
  - the Analyzer's list-name map (shown under each company name) gets sp500:'S&amp;P 500'.
"""
import re, sys

OPT = '<option value="sp500">S&amp;P 500</option>'


def install(s):
    def fix_select(m):
        sel = m.group(0)
        if 'value="sp500"' in sel:
            return sel
        return sel.replace('<option value="nasdaq100">Nasdaq 100</option>', '<option value="nasdaq100">Nasdaq 100</option>' + OPT, 1)
    s = re.sub(r'<select id="[^"]*"[^>]*><option value="">All lists</option>.*?</select>', fix_select, s, flags=re.S)
    if "nasdaq100:'Nasdaq 100', sp500_top100:" in s:
        s = s.replace("nasdaq100:'Nasdaq 100', sp500_top100:", "nasdaq100:'Nasdaq 100', sp500:'S&amp;P 500', sp500_top100:")
    return s


if __name__ == '__main__':
    s = install(open(sys.argv[1]).read())
    open(sys.argv[2], 'w').write(s)
    print('list filters with the S&P 500 option:', len(re.findall(r'value="sp500"', s)))
