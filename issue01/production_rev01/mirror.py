"""Review 02: a push-end view seen from the push end has side A (y = 0) on the RIGHT. The views are drawn with y to the right,
so they are mirrored after drawing: x axis inverted, left/right text anchors swapped so labels stay outside the drawing."""


def mirror_x(ax):
    ax.invert_xaxis()
    for t in ax.texts:
        ha = t.get_ha()
        if ha == "left":
            t.set_ha("right")
        elif ha == "right":
            t.set_ha("left")
