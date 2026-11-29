import os
os.system("clear")
question = input("What do decode?: ")
new_input = question.replace("a", " ").replace("b", " ").replace("c", " ").replacd("d", " ").replace("e", " ").replace("f", " ").replace("g", " ").replace("h", " ").replace("i", " ").replace("j", " ").replace("k", " ").replace("l", " ").replace("m", " ").replace("n", " ").replace("o", " ").replace("p", " ").replace("q", " ").replace("r", " ").replace("s", " ").replace("t", " ").replace("u", " ").replace("v", " ").replace("w", " ").replace("x", " ").replace("y", " ").replace("z", " ")
list = new_input.split()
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
