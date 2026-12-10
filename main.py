"""Write the original inspired-by Sauvage home recipe for make.fun."""

import os
from pathlib import Path


RECIPE = """Sauvage at Home: original inspired-by recipe
30 g, 15% aromatics w/w. Use a 0.01 g scale.
Stocks: separately dissolve 1 g each of ambroxan, vanillin (vanilla), Sichuan pepper essential oil and star anise essential oil in 9 g perfumer's alcohol: four 10% w/w stocks.
Base: 18 g ambroxan stock + 0.60 g vanillin stock.
Heart: 0.85 g lavender essential oil + 0.80 g pepper stock + 0.10 g anise stock.
Top: 1.70 g Calabrian bergamot FCF essential oil.
Mix base until clear, then heart, then top. Seal this 22.05 g premix in glass; rest cool/dark 7 days, swirl daily. Add 7.95 g perfumer's alcohol: 30 g with 4.50 g aromatics (1.80+0.06+0.85+0.08+0.01+1.70), hence 15%. Rest sealed, cool/dark 3 weeks; swirl daily.
Safety: Ventilate; flammable alcohol: no flames, sparks or heating. Patch-test finished perfume on a small skin area; wait 48 hours; stop if irritated. Avoid eyes/broken skin; store sealed, cool/dark, away from children."""


output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
