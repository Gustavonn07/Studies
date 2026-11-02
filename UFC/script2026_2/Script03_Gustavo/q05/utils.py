def bubble_sort(value, attribute):
  for i in range(len(value)):
      for j in range(len(value) - 1):
          if value[j][attribute] < value[j + 1][attribute]:
              value[j], value[j + 1] = value[j + 1], value[j]

  return value