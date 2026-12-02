import array as arr

# Snack box1
Snack_box1 = {"apple", "Oranges", "pineapple", "Biscuits", "Chips"}
print(Snack_box1)

# Snack box2
Snack_box2 = {"Chips", "Biscuits", "Candy", "Oranges" }
print(Snack_box2)

# Adding to snack box
Snack_box1.add("Banana")
print(Snack_box1)

# Common snacks
Snack_box1 = Snack_box2.intersection(Snack_box1)
print(Snack_box1)

# Array And adding to array
Snack_count = arr.w('i'[5,7,2,6,9])
Snack_count.insert(1, 8)
