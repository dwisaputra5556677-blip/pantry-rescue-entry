import os

ENTRY = """Midnight Garlic-Chilli Oil Noodles (serves 1, 10 minutes)
Ingredients: 90 g dried noodles; 2 tbsp neutral oil; 3 garlic cloves, sliced; 1 tsp chilli flakes; 1 tbsp soy sauce; 1 tsp rice vinegar; 1/2 tsp sugar; 1 spring onion, sliced; 1 egg (optional); 1 tsp sesame seeds.
Ratio to remember: 2 oil : 1 soy : 1/2 vinegar, per portion of noodles.
Method: 1) Boil noodles in salted water until just tender; save 60 ml cooking water, drain. 2) Warm oil on low, fry garlic until pale gold, then add chilli flakes off the heat for 20 seconds. 3) Stir in soy, vinegar and sugar; toss noodles through with splashes of cooking water until glossy. 4) Top with spring onion, sesame and a fried egg if you have one.
Pro tip: bloom the chilli in hot garlic oil, never in a dry pan — it turns bitter in seconds."""

def validate(entry):
    assert 600 <= len(entry) <= 950, "card 600-950 chars, cap 1000"
    assert "Ingredients:" in entry and "Method:" in entry and "Pro tip:" in entry

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
print(len(ENTRY))
