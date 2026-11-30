import os
def decode():
  os.system("clear")
  question = input("What do decode?: ")
  new_input = question.replace("A", " ").replace("B", " ").replace("C", " ").replace("D", " ").replace("E", " ").replace("F", " ").replace("G", " ").replace("H", " ").replace("I", " ").replace("J", " ").replace("K", " ").replace("L", " ").replace("M", " ").replace("N", " ").replace("O", " ").replace("P", " ").replace("Q", " ").replace("R", " ").replace("S", " ").replace("T", " ").replace("U", " ").replace("V", " ").replace("W", " ").replace("X", " ").replace("Y", " ").replace("Z", " ")
  list = new_input.split()
  output = ""
  for number in list:
    if int(number) > 0 and int(number) < 500:
      output += "a"
    if int(number) > 500 and int(number) < 1000:
      output += "b"
    if int(number) > 1000 and int(number) <= 1499:
      output += "c"
    if int(number) > 1500 and int(number) <= 2000:
      output += "d"
    if int(number) > 2000 and int(number) <= 2500:
      output += "e"
    if int(number) > 2500 and int(number) <= 3000:
      output += "f"
    if int(number) > 3000 and int(number) <= 3500:
      output += "g"
    if int(number) > 3500 and int(number) <= 4000:
      output += "h"
    if int(number) > 4000 and int(number) <= 4500:
      output += "i"
    if int(number) > 4500 and int(number) <= 5000:
      output += "j"
    if int(number) > 5000 and int(number) <= 5500:
      output += "k"
    if int(number) > 5500 and int(number) <= 6000:
      output += "l"
    if int(number) > 6000 and int(number) <= 6500:
      output += "m"
    if int(number) > 6500 and int(number) <= 7000:
      output += "n"
    if int(number) > 7000 and int(number) <= 7500:
      output += "o"
    if int(number) > 7500 and int(number) <= 8000:
      output += "p"
    if int(number) > 8000 and int(number) <= 8500:
      output += "q"
    if int(number) > 8500 and int(number) <= 9000:
      output += "r"
    if int(number) > 9000 and int(number) <= 9500:
      output += "s"
    if int(number) > 9500 and int(number) <= 10000:
      output += "t"
    if int(number) > 10000 and int(number) <= 10500:
      output += "u"
    if int(number) > 10500 and int(number) <= 11000:
      output += "v"
    if int(number) > 11000 and int(number) <= 11500:
      output += "w"
    if int(number) > 11500 and int(number) <= 12000:
      output += "x"
    if int(number) > 12000 and int(number) <= 12500:
      output += "y"
    if int(number) > 12500 and int(number) <= 13000:
      output += "z"
  print("Decoded String: " + output)