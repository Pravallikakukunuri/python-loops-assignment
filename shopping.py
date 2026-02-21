shopping_list = [
    {"item": "Milk", "price": 50},
    {"item": "Bread", "price": 30},
    {"item": "Eggs", "price": 60},
    {"item": "Rice", "price": 120}
]
shopping_list.append({"item": "Butter", "price": 80})
print("Shopping List:", shopping_list)
shopping_list.remove(shopping_list[0])
print("Updated Shopping List:", shopping_list)
print("\nItems in the shopping list:", len(shopping_list))
total_cost = sum(item["price"] for item in shopping_list)
print("Total Cost:", total_cost)
# highest_priced_item = max(shopping_list, key=lambda x: x["price"])
# print("Highest Priced Item:", highest_priced_item)
# print("Total Cost:", total_cost)
for item in shopping_list:
    if item["price"] >100:
        print("Expensive Item:", item)
        print("Total Cost:", total_cost)
summary = {
    "total_items": len(shopping_list),
    "total_cost": total_cost,
    "average_price": round(total_cost / len(shopping_list), 2) if shopping_list else 0
}
print("Summary:", summary)




           
