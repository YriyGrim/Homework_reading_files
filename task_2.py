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


def get_shop_list_by_dishes(dishes, person):
    """Возвращает  ловарь с названием ингредиентов и его количеством для блюд"""
    shop_list = {}
    for dish in dishes:
        if dish not in cook_book:
            print(f'Блюдо "{dish}" отсутствует в книге рецептов')
            continue
        ingredients = cook_book.get(dish)
        for ingredient in ingredients:
            name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person
            measure = ingredient['measure']
            
            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {
                    'quantity': quantity,
                    'measure': measure
                }
    return shop_list

cook_book = recipes_in_book('recipes.txt')

shop = get_shop_list_by_dishes(['Оливье'], 1)

print(shop)
                    