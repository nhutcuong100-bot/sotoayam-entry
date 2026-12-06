import os

TEXT = """Soto Ayam — Golden Indonesian Chicken Soup

Ingredients: 500 g bone-in chicken thighs; 1.5 L water; 2 lemongrass, bruised; 3 cm galangal; 2 cm turmeric; 4 shallots, 3 garlic; 2 bay leaves; 1 tsp salt, 1/2 tsp pepper; 100 g vermicelli; 100 g bean sprouts; 2 boiled eggs; 1 lime; fried shallots, celery, sambal.

1. Simmer chicken in the water on medium-low, 25 min, skimming foam; keep broth clear, never boiling hard.
2. Pound shallots, garlic, turmeric to a paste; fry 2 min till fragrant; add with lemongrass, galangal, bay; simmer 10 min.
3. Shred chicken off the bone; season broth with salt and pepper.
4. Soak vermicelli 3 min in hot water; drain. Bowl with chicken, sprouts, halved eggs; ladle broth over.
5. Top with lime, fried shallots and celery; sambal on the side.

Warm golden broth, fragrant with lemongrass and turmeric; tender chicken melting into noodles — comfort in a bowl.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
