#średnio
# Weekly meal plan [Breakfast, Lunch, Dinner] for 7 days
meal_plan = [
   ["Oatmeal", "Grilled Chicken Salad", "Spaghetti"],
   ["Pancakes", "Sandwich", "Steak"],
   ["Smoothie", "Chicken Wrap", "Salmon"],
   ["Eggs", "Pasta", "Soup"],
   ["Toast", "Burrito", "Pizza"],
   ["Cereal", "Salad", "Fish Tacos"],
   ["Bagel", "Rice and Beans", "Stir-fry"]
]

# Returns a week day name
def weekday(n):
   weekdays = ["Monday", "Tuesday", "Wednesday",
      "Thursday", "Friday", "Saturday", "Sunday"]
   return weekdays[n-1]

# Prints weekly meal plan
print("WEEKLY MEAL PLAN")
print("(Breakfast, Lunch, Dinner)")
print("==========================")
print(f"Monday: {meal_plan[0][0]}, {meal_plan[0][1]}, {meal_plan[0][2]}")
print(f"Tuesday: {meal_plan[1][0]}, {meal_plan[1][1]}, {meal_plan[1][2]}")
print(f"Wednesday: {meal_plan[2][0]}, {meal_plan[2][1]}, {meal_plan[2][2]}")
print(f"Thursday: {meal_plan[3][0]}, {meal_plan[3][1]}, {meal_plan[3][2]}")
print(f"Friday: {meal_plan[4][0]}, {meal_plan[4][1]}, {meal_plan[4][2]}")
print(f"Saturday: {meal_plan[5][0]}, {meal_plan[5][1]}, {meal_plan[5][2]}")
print(f"Sunday: {meal_plan[6][0]}, {meal_plan[6][1]}, {meal_plan[6][2]}")

