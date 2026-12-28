# Pytania do quizu.
#
# Kazde pytanie zawiera:
# 1) tresc pytania (text)
# 2) typ (type)
# 3) pole, pod ktorym mozna zapisac odpowiedz uzytkownika (field)
# 4) mozliwe odpowiedzi (answers)
#
# Typy pytan:
# single   - wybór jednej odpowiedzi; next jest zapisane przy odpowiedzi.
# multiple - wybór kilku odpowiedzi; next jest wspólne dla całego pytania.
# optional - można przejść dalej bez zaznaczania odpowiedzi.
#
# value to wartość zapisywana na potrzeby rekomendacji.
# value = None oznacza brak preferencji przy wyborze pojedynczym.
# next = None oznacza koniec quizu i przejście do rekomendacji.


START_QUESTION = "meal"

QUESTIONS = {
    # WYBÓR POSIŁKU

    "meal": {
        "text": "Na jaki posiłek masz ochotę?",
        "type": "single",
        "field": "meal",
        "answers": [
            {"text": "Śniadanie", "value": "breakfast", "next": "breakfast_taste"},
            {"text": "Obiad", "value": "lunch", "next": "lunch_taste"},
            {"text": "Kolacja", "value": "dinner", "next": "dinner_taste"},
            {"text": "Przekąska", "value": "snack", "next": "snack_taste"},
        ],
    },

    # ŚNIADANIE

    "breakfast_taste": {
        "text": "Na jakie śniadanie masz ochotę?",
        "type": "single",
        "field": "taste",
        "answers": [
            {"text": "Na słodko", "value": "sweet", "next": "breakfast_sweet"},
            {"text": "Na słono", "value": "savory", "next": "breakfast_savory"},
            {"text": "Bez znaczenia", "value": None, "next": "diet"},
        ],
    },

    "breakfast_sweet": {
        "text": "Co najchętniej zjesz na słodkie śniadanie?",
        "type": "single",
        "field": "dish_type",
        "answers": [
            {"text": "Owsiankę lub jaglankę", "value": "porridge", "next": "sweet_ingredients"},
            {"text": "Placuszki lub naleśniki", "value": "pancakes", "next": "sweet_ingredients"},
            {"text": "Jogurt z dodatkami", "value": "yogurt_bowl", "next": "sweet_ingredients"},
            {"text": "Koktajl", "value": "smoothie", "next": "sweet_ingredients"},
            {"text": "Bez znaczenia", "value": None, "next": "sweet_ingredients"},
        ],
    },

    "breakfast_savory": {
        "text": "Co najchętniej zjesz na słone śniadanie?",
        "type": "single",
        "field": "dish_type",
        "answers": [
            {"text": "Kanapki lub tosty", "value": "sandwich", "next": "savory_ingredients"},
            {"text": "Danie z jajek", "value": "egg_dish", "next": "savory_ingredients"},
            {"text": "Wytrawne placuszki", "value": "pancakes", "next": "savory_ingredients"},
            {"text": "Sałatkę", "value": "salad", "next": "savory_ingredients"},
            {"text": "Bez znaczenia", "value": None, "next": "savory_ingredients"},
        ],
    },

    # OBIAD

    "lunch_taste": {
        "text": "Na jaki obiad masz ochotę?",
        "type": "single",
        "field": "taste",
        "answers": [
            {"text": "Na słono", "value": "savory", "next": "lunch_savory"},
            {"text": "Na słodko", "value": "sweet", "next": "lunch_sweet"},
            {"text": "Bez znaczenia", "value": None, "next": "diet"},
        ],
    },

    "lunch_savory": {
        "text": "Na jaki rodzaj dania obiadowego masz ochotę?",
        "type": "single",
        "field": "dish_type",
        "answers": [
            {"text": "Makaron", "value": "pasta", "next": "savory_ingredients"},
            {"text": "Danie z ryżem lub kaszą", "value": "rice_grains", "next": "savory_ingredients"},
            {"text": "Zupę", "value": "soup", "next": "savory_ingredients"},
            {"text": "Danie z ziemniakami", "value": "potato_dish", "next": "savory_ingredients"},
            {"text": "Sałatkę", "value": "salad", "next": "savory_ingredients"},
            {"text": "Danie jednogarnkowe", "value": "one_pot", "next": "savory_ingredients"},
            {"text": "Bez znaczenia", "value": None, "next": "savory_ingredients"},
        ],
    },

    "lunch_sweet": {
        "text": "Co najchętniej zjesz na słodki obiad?",
        "type": "single",
        "field": "dish_type",
        "answers": [
            {"text": "Naleśniki lub placuszki", "value": "pancakes", "next": "sweet_ingredients"},
            {"text": "Pierogi lub knedle", "value": "dumplings", "next": "sweet_ingredients"},
            {"text": "Danie z ryżem lub kaszą", "value": "rice_grains", "next": "sweet_ingredients"},
            {"text": "Makaron na słodko", "value": "pasta", "next": "sweet_ingredients"},
            {"text": "Bez znaczenia", "value": None, "next": "sweet_ingredients"},
        ],
    },

    # KOLACJA

    "dinner_taste": {
        "text": "Na jaką kolację masz ochotę?",
        "type": "single",
        "field": "taste",
        "answers": [
            {"text": "Na słono", "value": "savory", "next": "dinner_savory"},
            {"text": "Na słodko", "value": "sweet", "next": "dinner_sweet"},
            {"text": "Bez znaczenia", "value": None, "next": "diet"},
        ],
    },

    "dinner_savory": {
        "text": "Co najchętniej zjesz na kolację?",
        "type": "single",
        "field": "dish_type",
        "answers": [
            {"text": "Kanapki lub tosty", "value": "sandwich", "next": "savory_ingredients"},
            {"text": "Sałatkę", "value": "salad", "next": "savory_ingredients"},
            {"text": "Wrap lub tortillę", "value": "wrap", "next": "savory_ingredients"},
            {"text": "Zupę", "value": "soup", "next": "savory_ingredients"},
            {"text": "Inne danie na ciepło", "value": "hot_dish", "next": "savory_ingredients"},
            {"text": "Bez znaczenia", "value": None, "next": "savory_ingredients"},
        ],
    },

    "dinner_sweet": {
        "text": "Co najchętniej zjesz na słodką kolację?",
        "type": "single",
        "field": "dish_type",
        "answers": [
            {"text": "Placuszki lub naleśniki", "value": "pancakes", "next": "sweet_ingredients"},
            {"text": "Owsiankę lub jaglankę", "value": "porridge", "next": "sweet_ingredients"},
            {"text": "Jogurt z dodatkami", "value": "yogurt_bowl", "next": "sweet_ingredients"},
            {"text": "Kanapki na słodko", "value": "sandwich", "next": "sweet_ingredients"},
            {"text": "Bez znaczenia", "value": None, "next": "sweet_ingredients"},
        ],
    },

    # PRZEKĄSKA

    "snack_taste": {
        "text": "Na jaką przekąskę masz ochotę?",
        "type": "single",
        "field": "taste",
        "answers": [
            {"text": "Na słodko", "value": "sweet", "next": "snack_sweet"},
            {"text": "Na słono", "value": "savory", "next": "snack_savory"},
            {"text": "Bez znaczenia", "value": None, "next": "diet"},
        ],
    },

    "snack_sweet": {
        "text": "Jaki rodzaj słodkiej przekąski wybierasz?",
        "type": "single",
        "field": "dish_type",
        "answers": [
            {"text": "Owoce lub sałatkę owocową", "value": "fruit", "next": "sweet_ingredients"},
            {"text": "Deser", "value": "dessert", "next": "sweet_ingredients"},
            {"text": "Ciasto lub ciastka", "value": "pastry", "next": "sweet_ingredients"},
            {"text": "Koktajl", "value": "smoothie", "next": "sweet_ingredients"},
            {"text": "Bez znaczenia", "value": None, "next": "sweet_ingredients"},
        ],
    },

    "snack_savory": {
        "text": "Jaki rodzaj słonej przekąski wybierasz?",
        "type": "single",
        "field": "dish_type",
        "answers": [
            {"text": "Warzywa z dipem", "value": "vegetables_dip", "next": "savory_ingredients"},
            {"text": "Kanapki lub grzanki", "value": "sandwich", "next": "savory_ingredients"},
            {"text": "Wrap lub tortillę", "value": "wrap", "next": "savory_ingredients"},
            {"text": "Chrupiącą przekąskę", "value": "crispy_snack", "next": "savory_ingredients"},
            {"text": "Bez znaczenia", "value": None, "next": "savory_ingredients"},
        ],
    },

    # PREFEROWANE SKŁADNIKI - wybór wielokrotny

    "sweet_ingredients": {
        "text": "Jakie dodatki lubisz w słodkich potrawach?",
        "type": "multiple",
        "field": "preferred_ingredients",
        "optional": True,
        "answers": [
            {"text": "Banany", "value": "banana"},
            {"text": "Jabłka", "value": "apple"},
            {"text": "Truskawki", "value": "strawberry"},
            {"text": "Borówki", "value": "blueberry"},
            {"text": "Kakao lub czekolada", "value": "chocolate"},
            {"text": "Orzechy", "value": "nuts"},
            {"text": "Cynamon", "value": "cinnamon"},
        ],
        "next": "diet",
    },

    "savory_ingredients": {
        "text": "Jakie składniki chętnie zjesz?",
        "type": "multiple",
        "field": "preferred_ingredients",
        "optional": True,
        "answers": [
            {"text": "Pomidory", "value": "tomato"},
            {"text": "Papryka", "value": "bell_pepper"},
            {"text": "Szpinak", "value": "spinach"},
            {"text": "Brokuły", "value": "broccoli"},
            {"text": "Pieczarki", "value": "mushroom"},
            {"text": "Cukinia", "value": "zucchini"},
            {"text": "Cebula", "value": "onion"},
            {"text": "Czosnek", "value": "garlic"},
        ],
        "next": "savory_diet",
    },

    "savory_diet": {
        "text": "Jakie danie wybierasz ze względu na rodzaj diety?",
        "type": "single",
        "field": "diet",
        "answers": [
            {"text": "Z mięsem", "value": "with_meat", "next": "excluded_ingredients"},
            {"text": "Z rybą", "value": "with_fish", "next": "excluded_ingredients"},
            {"text": "Bez mięsa, ale ryby są OK", "value": "pescatarian", "next": "excluded_ingredients"},
            {"text": "Wegetariańskie", "value": "vegetarian", "next": "excluded_ingredients"},
            {"text": "Wegańskie", "value": "vegan", "next": "excluded_ingredients"},
            {"text": "Bez ograniczeń", "value": None, "next": "excluded_ingredients"},
        ],
    },

    # POZOSTAŁE PYTANIA

    "diet": {
        "text": "Czy masz ograniczenia lub preferencje dotyczące diety?",
        "type": "single",
        "field": "diet",
        "answers": [
            {"text": "Bez ograniczeń", "value": None, "next": "excluded_ingredients"},
            {"text": "Bez mięsa, ale ryby są OK", "value": "pescatarian", "next": "excluded_ingredients"},
            {"text": "Wegetariańska", "value": "vegetarian", "next": "excluded_ingredients"},
            {"text": "Wegańska", "value": "vegan", "next": "excluded_ingredients"},
        ],
    },

    "excluded_ingredients": {
        "text": "Jakich składników chcesz uniknąć?",
        "type": "multiple",
        "field": "excluded_ingredients",
        "optional": True,
        "answers": [
            {"text": "Mleko i produkty mleczne", "value": "dairy"},
            {"text": "Jajka", "value": "eggs"},
            {"text": "Orzechy", "value": "nuts"},
            {"text": "Orzeszki ziemne", "value": "peanuts"},
            {"text": "Produkty zawierające gluten", "value": "gluten"},
            {"text": "Soja", "value": "soy"},
            {"text": "Ryby", "value": "fish"},
            {"text": "Owoce morza inne niż ryby", "value": "seafood"},
            {"text": "Pieczarki", "value": "mushroom"},
            {"text": "Cebula", "value": "onion"},
            {"text": "Czosnek", "value": "garlic"},
            {"text": "Pomidory", "value": "tomato"},
        ],
        "next": "time",
    },

    "time": {
        "text": "Ile czasu masz na przygotowanie posiłku?",
        "type": "single",
        "field": "max_time",
        "answers": [
            {"text": "Do 15 minut", "value": 15, "next": "hunger"},
            {"text": "Do 30 minut", "value": 30, "next": "hunger"},
            {"text": "Do godziny", "value": 60, "next": "difficulty"},
            {"text": "Bez ograniczeń", "value": None, "next": "difficulty"},
        ],
    },

    "hunger": {
        "text": "Jak bardzo jesteś głodny/głodna?",
        "type": "single",
        "field": "satiety",
        "answers": [
            {"text": "Mam ochotę na coś małego", "value": "light", "next": None},
            {"text": "Średnio", "value": "medium", "next": None},
            {"text": "Mam ochotę na sycące danie", "value": "filling", "next": None},
            {"text": "Bez znaczenia", "value": None, "next": None},
        ],
    },

    "difficulty": {
        "text": "Jaki poziom trudności przygotowania preferujesz?",
        "type": "single",
        "field": "difficulty",
        "answers": [
            {"text": "Łatwy", "value": "easy", "next": "hunger"},
            {"text": "Średni", "value": "medium", "next": "hunger"},
            {"text": "Dowolny", "value": None, "next": "hunger"},
        ],
    },
}
