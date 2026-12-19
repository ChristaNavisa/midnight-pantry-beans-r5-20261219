import os

CARD = """Smoky White Beans on Garlic Toast (serves 1, 10 min)
Ingredients: 1 thick slice bread; 200g canned white beans, drained (keep 3 tbsp liquid); 1 tbsp olive oil; 1 garlic clove, sliced; 1 tsp tomato paste; 1/2 tsp smoked paprika; 1/4 tsp chilli flakes; 1/4 tsp salt; 1 tsp vinegar or lemon juice; black pepper.
1. Toast bread until deeply golden.
2. Warm oil in a small pan on medium-low. Add garlic 30 seconds, until pale gold, not brown.
3. Stir in tomato paste, paprika and chilli 20 seconds; it should darken and smell sweet.
4. Add beans, their liquid and salt. Simmer 3 minutes, mashing a third of the beans with a fork so they make their own sauce.
5. Off the heat, add vinegar and pepper. Spoon over toast, sauce and all; mop the pan with the crust.
Pro tip: acid goes in last, off the heat - it wakes up canned beans without dulling the paprika, and the mashed third means no cream and no sad, dry toast."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
