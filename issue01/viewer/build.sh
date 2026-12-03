#!/bin/bash
# Internal 3D explorer of the cart model (never part of the shop package). Rebuilds flag-cart-explorer.html from the current model.
set -e
cd "$(dirname "$0")"
python3 export.py
python3 - <<'PY'
s = open("page_src.html").read()
open("flag-cart-explorer.html", "w").write(s.replace("/*META*/", open("cart.json").read()).replace("/*BIN*/", open("cart.b64").read()))
print("flag-cart-explorer.html written")
PY
