# 5. The Liquid Swapper (Logic Puzzle)

# In memory, the values are stored in their respective values. liquid A stored in glass A AND liquid B stored in glass B
glass_a = input("What is in glass A? ")
glass_b = input("What is in glass B? ")

print("Original: Glass A has " + glass_a + ", Glass B has " + glass_b + ".")

# Here when it comes to memory, a third variable needs to be introduced to hold one of the values, so we do not end up
# reassigning back the value to the other variable. Glass C stored one of the variables, the changes take place with the
# other variables, and the third variable that was introduced gets assigned to the 2nd variable. And that is how the
# swap is possible.
glass_c = glass_a
glass_a = glass_b
glass_b = glass_c

print("\n...swapping...\n")
print("Result: Glass A has " + glass_a + ", Glass B has " + glass_b + ".")
