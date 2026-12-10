# Sauvage at Home: One DIY Recipe
import os

PARTS = [
    "Sauvage at Home — an original inspired-by recipe (not the commercial formula)",
    "",
    "Make 10 g of concentrate on a 0.01 g scale. Base first: ambroxan (Ambrox Super) 2.20 g, Iso E Super 2.00 g, cedarwood oil 0.70 g, vetiver oil 0.25 g, patchouli oil 0.20 g, labdanum resinoid 0.20 g, vanilla absolute 0.25 g. Heart next: lavender oil 0.90 g, Sichuan pepper oil 0.35 g (or black pepper 0.25 g), geranium oil 0.30 g, elemi oil 0.40 g, star anise oil just 0.08 g — it shouts. Top last: bergamot FCF oil 1.60 g. Top up with dipropylene glycol 0.57 g to reach 10.00 g. Stir gently in a clean amber glass bottle; if the ambroxan or labdanum is stubborn, warm the closed bottle in lukewarm (not hot) water for 5 minutes and stir again.",
    "",
    "Macerate the concentrate 7 days in a dark cupboard, shaking once a day. Then dilute to an 18% eau de toilette: 1.80 g concentrate + 8.20 g perfumer's alcohol (96% ethanol) in a spray bottle. Rest it 14 days minimum, 28 for the pepper and lavender to settle into the ambroxan base; shake daily for the first week, then leave it alone. If it turns cloudy, chill it overnight and pass it through a coffee filter, then rest 48 hours before judging. Expect the bergamot-pepper blast first, lavender and anise in the middle, and a dry ambroxan-vanilla trail — close in spirit, honestly not a clone.",
    "",
    "Safety: check each material's SDS and IFRA limit for leave-on use before blending (bergamot FCF is chosen to cut phototoxicity, but limits still apply). Patch-test a drop on the inner forearm and wait 24 hours; stop if it itches or reddens. Ethanol is flammable — blend away from flames and stoves, with ventilation, no smoking. Never ingest, keep away from eyes, children and pets, label the bottle with ingredients and date, and store it cool and dark.",
]
TEXT = "\n".join(PARTS)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(TEXT)  # recipe
