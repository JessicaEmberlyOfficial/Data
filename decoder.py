import os
os.system("clear")
question = input("What do decode?: ")
new_input = question.replace("a", " ").replace("b", " ").replace("c", " ")
list = new_input.split()
print(list)
one = list[0].replace("[", "").replace("]", "").replace("'", "")
two = list[1].replace("[", "").replace("]", "").replace("'", "")
three = list[2].replace("[", "").replace("]", "").replace("'", "")
output = ""
if int(one) < 0:
  output += "a"
elif int(one) > 0 and int(one) < 500:
  output += "b"
elif int(one) > 500:
  output += "c"

if int(two) > 0 and int(two) < 500:
  output += "b"
elif int(two) > 500:
  output += "c"
elif int(two) < 0:
  output += "a"

if int(three) > 500:
  output += "c"
elif int(three) > 0 and int(three) < 500:
  output += "b"
elif int(three)  < 0:
  output += "a"
print(output)