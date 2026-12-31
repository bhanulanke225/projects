import os
from cryptography.fernet import Fernet


def write_key():
  """Generates a new secret key and saves it to key.key."""
  key = Fernet.generate_key()
  with open("key.key", "wb") as key_file:
    key_file.write(key)


def load_key():
  """Loads the secret key from key.key (creates one if missing)."""
  if not os.path.exists("key.key"):
    write_key()
  with open("key.key", "rb") as key_file:
    return key_file.read()


key = load_key()
fer = Fernet(key)


def add():
  website = input("website name: ").lower()
  username = input("username: ")
  password = input("password: ")

  encrypted_password = fer.encrypt(password.encode()).decode()

  with open("password.txt", mode="a") as f:
    f.write(f"{website}|{username}|{encrypted_password}\n")
  print("password saved....")


def view():
  try:
    with open("password.txt", mode="r") as f:
      for line in f:
        website, username, encrypted_password = line.strip().split("|")
        decrypted_password = fer.decrypt(encrypted_password.encode()).decode()
        print(
            f"website: {website} | username: {username} | password:"
            f" {decrypted_password}"
        )
  except FileNotFoundError:
    print("password not saved yet....")


def search():
  search_name = input("enter your website name to search: ").lower()
  found = False
  try:
    with open("password.txt", mode="r") as f:
      for line in f:
        website, username, encrypted_password = line.strip().split("|")
        if search_name == website:
          decrypted_password = fer.decrypt(encrypted_password.encode()).decode()
          print(
              f"website: {website} | username: {username} | password:"
              f" {decrypted_password}"
          )
          found = True
    if not found:
      print("your search not found...")
  except FileNotFoundError:
    print("no passwords saved yet..")


while True:
  user_input = input("enter 1.Add 2.view 3.search 4.quit: ")

  if user_input == "1":
    add()
  elif user_input == "2":
    view()
  elif user_input == "3":
    search()
  elif user_input == "4":
    break
  else:
    print("Invalid option, try again.")
