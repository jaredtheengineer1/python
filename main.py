import random

occupants = ['enemy','friend','unoccupied']

# this might be more fun if it was weighted
# print(random.choice(occupants))

# print(occupants)
# print(random.random())

# easily re-roll dice
def roll_dice():
    return round(random.random() * 5) + 1 

# test that it's the numbers 1-6
#for i in range(300):
#    print(roll_dice())

# is there a map function in python? probably, but this is fine for now
# is there a weighted random function already?
def roll_to_occupant(roll):
  if roll == 1:
    return 'unoccupied'
  elif roll < 4:
    return 'friend'
  else: return 'enemy'

# checking roll_to_occupant
# for i in range(20):
#     roll = roll_dice()
#     print(roll_to_occupant(roll), roll)


# weighted_random_choice is copied code to understand what is happening
def weighted_random_choice(items, weights):
  if len(items) != len(weights):
    raise ValueError("Items and weights must be the same length")

  total = 0
  cumulative = []

  for w in weights:
      # total should be 1, 4, 10 on different loops
      total += w
      print("total:", total)
      # cumulative should be [1, 4, 10] at the end
      cumulative.append(total)

  # testing comments in weights loop\
  print(cumulative)
  r = random.uniform(0, total)
  print("what random number did we get?", r)
  # r is a random number between 0 and the total of the weights
  # it is a float, so it could be something like 2.5 or 7.8

  # what is enumerate?
  print (list(enumerate(cumulative)))
  for i, cutoff in enumerate(cumulative):
      print("what is i?", i)
      print("what is cutoff?", cutoff)

      if r < cutoff:
          # because r is a float, and we are passing whole numbers as cutoffs, we aren't ever going to match the number
          # the total is the maximum random number and i suspect that random.uniform(x, y) is not inclusive of x or y
          # outside of scope, but i believe that was represented as the set (x,y) in math, which is the same as saying x < r < y
          return items[i]

for i in range(50):
  print(weighted_random_choice(occupants, [1,3,6]))