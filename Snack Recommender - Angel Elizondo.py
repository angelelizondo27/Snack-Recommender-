import pandas as pd
import random
from sklearn.neighbors import NearestNeighbors


data = [
    {"name": "Apple Slices", "brand": "Dole", "type": "healthy", "category": "fruits", "calories": 60},
    {"name": "Banana", "brand": "Chiquita", "type": "healthy", "category": "fruits", "calories": 90},
    {"name": "Carrot Sticks", "brand": "Bolthouse Farms", "type": "healthy", "category": "fruits", "calories": 50},
    {"name": "Strawberries", "brand": "Driscoll’s", "type": "healthy", "category": "fruits", "calories": 45},
    {"name": "Blueberries", "brand": "Driscoll’s", "type": "healthy", "category": "fruits", "calories": 40},
    {"name": "Pineapple Chunks", "brand": "Del Monte", "type": "healthy", "category": "fruits", "calories": 80},
    {"name": "Mango Slices", "brand": "Del Monte", "type": "healthy", "category": "fruits", "calories": 100},
    {"name": "Grapes", "brand": "Sun World", "type": "healthy", "category": "fruits", "calories": 70},
    {"name": "Watermelon Cubes", "brand": "Nature’s Promise", "type": "healthy", "category": "fruits", "calories": 50},
    {"name": "Kiwi Slices", "brand": "Zespri", "type": "healthy", "category": "fruits", "calories": 60},
    {"name": "Papaya Cubes", "brand": "Caribbean Gold", "type": "healthy", "category": "fruits", "calories": 90},
    {"name": "Clementine", "brand": "Cuties", "type": "healthy", "category": "fruits", "calories": 40},
    {"name": "Pear Slices", "brand": "Dole", "type": "healthy", "category": "fruits", "calories": 70},
    {"name": "Apple Chips", "brand": "Bare Snacks", "type": "healthy", "category": "fruits", "calories": 110},
    {"name": "Dried Mango", "brand": "Made in Nature", "type": "healthy", "category": "fruits", "calories": 130},

    {"name": "Greek Yogurt", "brand": "Chobani", "type": "healthy", "category": "etc", "calories": 120},
    {"name": "Mixed Nuts", "brand": "Planters", "type": "healthy", "category": "etc", "calories": 160},
    {"name": "Almonds", "brand": "Blue Diamond", "type": "healthy", "category": "etc", "calories": 150},
    {"name": "Peanut Butter Pack", "brand": "Jif", "type": "healthy", "category": "etc", "calories": 190},

    {"name": "Popcorn", "brand": "SkinnyPop", "type": "healthy", "category": "chips", "calories": 100},
    {"name": "Veggie Chips", "brand": "Terra", "type": "healthy", "category": "chips", "calories": 130},
    {"name": "Popchips Sea Salt", "brand": "Popchips", "type": "healthy", "category": "chips", "calories": 120},
    {"name": "Lentil Chips", "brand": "Simply 7", "type": "healthy", "category": "chips", "calories": 130},
    {"name": "Quinoa Chips", "brand": "Eat Real", "type": "healthy", "category": "chips", "calories": 125},
    {"name": "Kale Chips", "brand": "Rhythm Superfoods", "type": "healthy", "category": "chips", "calories": 110},
    {"name": "Sweet Potato Chips", "brand": "Bare Snacks", "type": "healthy", "category": "chips", "calories": 150},
    {"name": "Protein Chips", "brand": "Quest", "type": "healthy", "category": "chips", "calories": 140},
    {"name": "Baked Pea Crisps", "brand": "Harvest Snaps", "type": "healthy", "category": "chips", "calories": 100},

    {"name": "Coconut Water", "brand": "Vita Coco", "type": "healthy", "category": "drinks", "calories": 60},
    {"name": "Sparkling Water", "brand": "LaCroix", "type": "healthy", "category": "drinks", "calories": 0},
    {"name": "Vitamin Water", "brand": "Glacéau", "type": "healthy", "category": "drinks", "calories": 120},
    {"name": "Kombucha", "brand": "GT’s Synergy", "type": "healthy", "category": "drinks", "calories": 70},
    {"name": "Green Smoothie", "brand": "Suja", "type": "healthy", "category": "drinks", "calories": 180},
    {"name": "Cold Pressed Juice", "brand": "Pressed Juicery", "type": "healthy", "category": "drinks", "calories": 140},
    {"name": "Matcha Latte", "brand": "Cha Cha Matcha", "type": "healthy", "category": "drinks", "calories": 110},
    {"name": "Almond Milk Latte", "brand": "Califia Farms", "type": "healthy", "category": "drinks", "calories": 80},
    {"name": "Iced Green Tea", "brand": "Teavana", "type": "healthy", "category": "drinks", "calories": 50},
    {"name": "Protein Shake", "brand": "Orgain", "type": "healthy", "category": "drinks", "calories": 150},

    {"name": "Lindt 85% Dark Chocolate", "brand": "Lindt", "type": "healthy", "category": "chocolates", "calories": 190},
    {"name": "Hu Dark Chocolate Bar", "brand": "Hu Kitchen", "type": "healthy", "category": "chocolates", "calories": 180},
    {"name": "Ghirardelli 72% Dark Squares", "brand": "Ghirardelli", "type": "healthy", "category": "chocolates", "calories": 190},
    {"name": "Alter Eco Super Blackout", "brand": "Alter Eco", "type": "healthy", "category": "chocolates", "calories": 200},
    {"name": "Green & Black’s Organic Dark", "brand": "Green & Black’s", "type": "healthy", "category": "chocolates", "calories": 190},

    {"name": "Hershey’s Milk Chocolate Bar", "brand": "Hershey’s", "type": "regular", "category": "chocolates", "calories": 210},
    {"name": "Snickers", "brand": "Mars", "type": "regular", "category": "chocolates", "calories": 250},
    {"name": "M&M’s", "brand": "Mars", "type": "regular", "category": "chocolates", "calories": 230},
    {"name": "Twix", "brand": "Mars", "type": "regular", "category": "chocolates", "calories": 250},
    {"name": "Kit Kat", "brand": "Nestlé", "type": "regular", "category": "chocolates", "calories": 240},
    {"name": "Reese’s Peanut Butter Cups", "brand": "Hershey’s", "type": "regular", "category": "chocolates", "calories": 220},
    {"name": "Milky Way", "brand": "Mars", "type": "regular", "category": "chocolates", "calories": 240},
    {"name": "Oreo Cookies", "brand": "Nabisco", "type": "regular", "category": "etc", "calories": 160},
    {"name": "Chips Ahoy!", "brand": "Nabisco", "type": "regular", "category": "etc", "calories": 160},
    {"name": "Beef Jerky", "brand": "Jack Link’s", "type": "regular", "category": "etc", "calories": 116},
    {"name": "Cheese Cubes", "brand": "Kraft", "type": "regular", "category": "etc", "calories": 110},
    {"name": "Lay’s Classic Chips", "brand": "Lay’s", "type": "regular", "category": "chips", "calories": 160},
    {"name": "Doritos Nacho Cheese", "brand": "Doritos", "type": "regular", "category": "chips", "calories": 150},
    {"name": "Cheetos Crunchy", "brand": "Cheetos", "type": "regular", "category": "chips", "calories": 160},
    {"name": "Ruffles Cheddar & Sour Cream", "brand": "Ruffles", "type": "regular", "category": "chips", "calories": 160},
    {"name": "Pringles Original", "brand": "Pringles", "type": "regular", "category": "chips", "calories": 150},
    {"name": "Takis Fuego", "brand": "Barcel", "type": "regular", "category": "chips", "calories": 140},
    {"name": "Coca-Cola", "brand": "Coca-Cola", "type": "regular", "category": "drinks", "calories": 140},
    {"name": "Pepsi", "brand": "PepsiCo", "type": "regular", "category": "drinks", "calories": 150},
    {"name": "Sprite", "brand": "Coca-Cola", "type": "regular", "category": "drinks", "calories": 140},
    {"name": "Dr Pepper", "brand": "Keurig Dr Pepper", "type": "regular", "category": "drinks", "calories": 150},
    {"name": "Mountain Dew", "brand": "PepsiCo", "type": "regular", "category": "drinks", "calories": 170},
    {"name": "Red Bull Energy Drink", "brand": "Red Bull", "type": "regular", "category": "drinks", "calories": 110},
    {"name": "Monster Energy", "brand": "Monster", "type": "regular", "category": "drinks", "calories": 210}
]


snacks = pd.DataFrame(data)
healthy_snacks = snacks[snacks["type"] == "healthy"].reset_index(drop=True)
regular_snacks = snacks[snacks["type"] == "regular"].reset_index(drop=True)


SHOWN = {}

def build_ordered_list(snack_type, category):
    df = healthy_snacks if snack_type == "healthy" else regular_snacks
    filtered = df[df["category"] == category].reset_index(drop=True)
    if filtered.empty:
        return []
    n = min(len(filtered), 10)
    # Use numpy array so NearestNeighbors is not fitted with feature names
    X = filtered[["calories"]].to_numpy()
    model = NearestNeighbors(n_neighbors=n)
    model.fit(X)
    median_val = filtered["calories"].median()
    _, idx = model.kneighbors([[median_val]])
    ordered = filtered.iloc[idx[0]].to_dict(orient="records")
    seen = {r["name"] for r in ordered}
    ordered += [r for r in filtered.to_dict(orient="records") if r["name"] not in seen]
    random.shuffle(ordered)
    return ordered

def get_next_batch(snack_type, category, k=3):
    key = (snack_type, category)
    shown = SHOWN.get(key, set())
    ordered = build_ordered_list(snack_type, category)
    available = [r for r in ordered if r["name"] not in shown]
    batch = available[:k]
    if batch:
        shown.update(r["name"] for r in batch)
        SHOWN[key] = shown
    return batch

def print_batch(batch, snack_type, category):
    if batch:
        print(f"\nHere are some {snack_type} {category} you might like:\n")
        for i in batch:
            print(f"🍴 {i['name']} — Brand: {i['brand']} ({i['calories']} cal)")
    else:
        print(f"\n⚠️ No more options left in '{category}' for {snack_type} snacks!")


print("🍫🥨 Welcome to the Smart Snack Recommender! 🥤🍎")
print("\n💡 Tip: You can also type 'surprise' anytime for a 🎰 Snack Roulette — a random pick from *any* snack!")

while True:
    snack_type = input("\nDo you want a healthy or regular snack? (or type 'surprise'): ").strip().lower()

    if snack_type == "surprise":
        pick = snacks.sample(1).iloc[0]
        print(f"\n🎰 Snack Roulette Result: {pick['name']} — Brand: {pick['brand']} ({pick['calories']} cal) [{pick['type'].capitalize()} - {pick['category']}]")
        again = input("\nWant to spin again? (yes/no): ").strip().lower()
        if again == "yes":
            continue
        else:
            print("\nReturning to Snack Recommender... 🍿")
            continue

    if snack_type not in ["healthy", "regular"]:
        print("I'll assume 'regular'.")
        snack_type = "regular"

    feeling = input("Are you feeling chips, chocolates, drinks, fruits, or something else? ").strip().lower()
    if feeling not in ["chips", "chocolates", "drinks", "fruits", "etc", "something else"]:
        feeling = "etc"

    if feeling == "something else":
        df = healthy_snacks if snack_type == "healthy" else regular_snacks
        pick = df.sample(1).iloc[0]
        print(f"\n🎁 Surprise {snack_type} snack: {pick['name']} — Brand: {pick['brand']} ({pick['calories']} cal)")
    else:
        batch = get_next_batch(snack_type, feeling, k=3)
        if batch:
            print_batch(batch, snack_type, feeling)
            while True:
                more = input("\nWant more options with the same profile? (yes/no): ").strip().lower()
                if more == "yes":
                    more_batch = get_next_batch(snack_type, feeling, k=3)
                    if more_batch:
                        print_batch(more_batch, snack_type, feeling)
                    else:
                        print(f"\n⚠️ No more options left in '{feeling}' for {snack_type} snacks!")
                        break
                else:
                    break
        else:
            print("\n😅 Sorry, I couldn’t find snacks for that combination.")

    again = input("\nWould you like to start a new search? (yes/no): ").strip().lower()
    if again != "yes":
        print("\nThanks for using the Snack Recommender! 🥨 See you next snack time! 🍫")
        break
    else:
        SHOWN.clear()
