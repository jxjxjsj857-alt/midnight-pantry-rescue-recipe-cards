import os

CARD = """MIDNIGHT TUNA AGLIO E OLIO — 12 min, serves 1
Need: 100g spaghetti; 80g tinned tuna in oil, drained; 3 tbsp olive oil; 2 garlic cloves, sliced; 1/2 tsp chilli flakes; 1/4 tsp fine salt; 2 tbsp dry breadcrumbs; 1 tsp lemon juice or white-wine vinegar; black pepper.
1. Boil pasta in 1L water + 2 tsp salt, 1 minute less than packet time. Save 200ml pasta water.
2. Meanwhile, medium-low: 1 tbsp oil + breadcrumbs, stir 2–3 min to deep gold. Tip onto a plate.
3. Same pan, low: remaining 2 tbsp oil, garlic, chilli, 90 seconds — pale gold, never brown.
4. Add pasta + 100ml pasta water; toss hard 60 seconds until glossy, splashing in more if dry.
5. Off heat: fold in tuna in big flakes, lemon/vinegar, salt, 6 grinds pepper. Rest 30 seconds.
6. Bowl, shower with crumbs, eat now.
PRO TIP: Never fry the tuna — it turns dry and fishy. Off-heat flakes warmed by the pasta stay silky, and the acid wakes everything up."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD + "\n")
print(len(CARD))
