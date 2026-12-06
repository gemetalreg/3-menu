food_category = input("Choose food category: ")

prices = {
    "чай": 100,
    "кофе": 110,
    "сок": 120,
    "борщ": 200,
    "щи": 210,
    "суп-пюре": 220,
    "торт": 300,
    "мороженое": 150,
    "фрукты": 200
}


match food_category:
    case "напиток":
        food = input("Choose from «чай», «кофе», «сок»: ")
        print(prices[food])
    case "суп":
        food = input("Choose from «борщ», «щи», «суп-пюре»: ")
        print(prices[food])
    case "десерт":
        food = input("Choose from «торт», «мороженое», «фрукты»: ")
        print(prices[food])
    case _:
        print("No such food")
