import sys; sys.path.insert(0, "/home/claude/cart")
import vtk_render as vr, cart_model as cm
G = 295
C = vr.layout(None, False, "cart", load=True)
vr.render(C, "/home/claude/cart/production_rev01/render_load.png", (-2200, -2700, 2500), (660, 270, 700 + G), size=(1400, 1200), view_angle=31, title=None)
C0 = vr.layout(None, False, "cart", load=False)
vr.render([p for p in C0 if p["group"] != "crate"], "/home/claude/cart/production_rev01/render_empty.png", (3600, -2300, 2400), (660, 250, 650 + G), size=(1400, 1200), view_angle=31, title=None)
vr.render([p for p in C0 if p["group"] != "crate"], "/home/claude/cart/production_rev01/render_under.png", (-600, -1800, -1900), (660, 270, 200 + G), size=(1400, 1000), view_angle=31, title=None, ground=False)
print("ok")
