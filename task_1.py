def recipes_in_book(book):
    """Возвращает словарь рецептов из файла."""
    cook_book = {}

    with open(book, encoding='utf-8') as f:
        lines = f.read().splitlines() 

    i = 0
    while i < len(lines):

        if not lines[i]:
            i += 1
            continue

        dish = lines[i]
        i += 1

        count_ingredients = int(lines[i])
        i += 1
        
        recipe = []

        for _ in range(count_ingredients):
            name, qty, msr = lines[i].split('|')
            ingredient = {
                'ingredient_name': name,
                'quantity': int(qty),
                'measure': msr
            }
            recipe.append(ingredient)
            i += 1

        cook_book[dish] = recipe
        i += 1
        
    return cook_book


cook_book = recipes_in_book('recipes.txt')
print(cook_book)
                    