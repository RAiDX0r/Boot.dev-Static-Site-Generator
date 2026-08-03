
def main():

  print(">>> >>> >>> OzTest 001")
  text = "start *1* middle *2* end"
  targets = ["1", "2"]

  remaining = text
  for target in targets:
      delimiter = f"*{target}*"
      before, remaining = remaining.split(delimiter, 1)
      print("before:", repr(before))
      print("remaining after this split:", repr(remaining))

  print(">>> >>> >>> OzTest 002")
  print("plain text with no delimiters".split("**"))
  print("this is **bold** text".split("**"))
  print("this is **unclosed bold text".split("**"))


  print(">>> >>> >>> OzTest 003")
  print("**This text is entirely markdown.**".split("**"))


  print(">>> >>> >>> OzTest 004")
  from test_ozutil import TestOzTest
  #TestOzTest.test_text_to_text_nodes_04(TestOzTest)


  from itertools import groupby
  string = "####OzTest "
  groups = groupby(string)
  result = [(label, sum(1 for _ in group)) for label, group in groups][0][1]
  print(">>> >>> >>> OzTest 005")
  print(result)


  print(">>> >>> >>> OzTest 005")
  splits = "".split(",")
  print(splits)
  print(f"len(splits) % 2:  {len(splits) % 2}")
  print(f"if len(splits) % 2 == 0:  {len(splits) % 2 == 0:}")

main()
