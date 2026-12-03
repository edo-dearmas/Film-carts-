"""Table auto-fit used by every shop sheet."""
import math, textwrap


def fit_tables(fig):
    """Shrink each table's font until every cell's text fits its cell; wrap what still overflows and grow those rows."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    for ax in fig.axes:
        for tb in ax.tables:
            if getattr(tb, "_fit_done", False):      # already fitted (sheets that stack tables fit as they go)
                continue
            tb._fit_done = True
            cells = tb.get_celld()

            def over():
                worst = 1.0
                for (ri, ci), c in cells.items():
                    t = c.get_text()
                    if not t.get_text():
                        continue
                    cw = c.get_window_extent(r).width * (1 - 2 * c.PAD)
                    tw = max(len(l) for l in t.get_text().split("\n")) and t.get_window_extent(r).width
                    worst = max(worst, tw / max(cw, 1))
                return worst
            fs = next(iter(cells.values())).get_text().get_fontsize()
            w = over()
            if w > 1.0:
                fs2 = max(5.4, fs * 0.97 / w)
                tb.set_fontsize(fs2)
                fig.canvas.draw()
            rows = {}
            for (ri, ci), c in cells.items():
                rows.setdefault(ri, []).append(c)
            for ri, cs in rows.items():
                nl = 1
                for c in cs:
                    t = c.get_text(); s = t.get_text()
                    if not s:
                        continue
                    cw = c.get_window_extent(r).width * (1 - 2 * c.PAD)
                    tw = t.get_window_extent(r).width
                    if tw > cw:
                        k = math.ceil(tw / cw)
                        n = max(6, int(len(s) * cw / tw * 0.93))     # characters that fit on one line (was len/k*0.92, which often gave one line too many)
                        s2 = "\n".join(textwrap.wrap(s, n))
                        t.set_text(s2); nl = max(nl, s2.count("\n") + 1)
                if nl > 1:
                    for c in cs:
                        c.set_height(c.get_height() * (1 + 0.85 * (nl - 1)))
            fig.canvas.draw()


