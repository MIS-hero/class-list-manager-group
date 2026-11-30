# Class List Manager - Group 10
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"] 


# ===== Each student adds her function BELOW this line =====
#Written by: Farah Alshammri (task1)
def count_names(names):
  return len (names)

#Written by: Aseel Aldaweesh (task3)
def sort_names(names):
    return sorted(names)

#Written by: Reem AlQahtani (task2)
def search_name(names, name):
  if name in names:
    return True
  else:
    return False

#Written by: Aljawharah Alammar (task8)
def remove_duplicates(names):
  unique_list = []

  for name in names:
    if name not in unique_list:
        unique_list.append(name)
  return unique_list


def main(): 
  print("Welcome to the Class List Manager!") 
  print("Class list:", names) 
  # Each student calls her function here, for example: 
  # print("Number of names:", count_names(names)) 
  print("Number of names:" , count_names(names)) #Written by: Farah Alshammri
  
  print("Sorted names:", sort_names(names)) #Written by: Aseel Aldaweesh

  # Written by Reem ALQahtani
  print("Is Reem in the list?")
  print(search_name(names, "Reem"))
  print("Is Alanoud in the list?")
  print(search_name(names, "Alanoud"))
  print("List without duplicates:", remove_duplicates(names))
        


main() 
