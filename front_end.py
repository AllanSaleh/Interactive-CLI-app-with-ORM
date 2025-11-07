from bp_auth import register_user, login
from bp_users import show_profile, update_profile, delete_user
from bp_posts import show_my_posts, create_post, update_post, delete_post
from bp_social import like_post, unlike_post, view_liked_posts

def welcome_menu():

  while True:
    print('''
------------- Welcome to Finstagram ----------------
    1.) Login
    2.) Register
''')

    choice = input("select (1 or 2) or quit:")

    if choice == '1':
      email = input("Email: ")
      password = input("Password: ")
      user_credentials = {
        'email': email,
        'password': password
      }
      user = login(user_credentials)
      if user:
        return user
    elif choice == '2':
      username = input("Username: ")
      email = input("Email: ")
      password = input("Password: ")
      bio = input("Bio: ")
      user_data = {
        'username': username,
        'email': email,
        'password': password,
        'bio': bio
      }
      new_user = register_user(user_data)
      if new_user:
        return new_user #automatically 'logging them in' setting our current user to the new_user
    elif choice == 'quit':
      return
    else:
      print("Wrong choice. Please try again")    

def user_menu(current_user):
  while True:
    print('''
1.) View Profile
2.) Update Profile
3.) Delete Profile
4.) Go Back
''')
    choice = input("Choose 1 - 4: ")
    if choice == '1':
      show_profile(current_user)
    elif choice == '2':
      current_user = update_profile(current_user)
    elif choice == '3':
      is_deleted = delete_user(current_user)
      if is_deleted:
        current_user = None
        main() #Recursively calling my main function to restart the program from the beginning
    elif choice == '4':
      return
    else:
      print("Invalid selection.")

def posts_menu(current_user):
  while True:
    print('''
1.) View all of my Posts
2.) Create Post
3.) Update Post
4.) Delete Post
5.) Go Back
''')
    choice = input("Choose 1 - 5: ")
    if choice == '1':
      show_my_posts(current_user) 
    elif choice == '2':
      create_post(current_user)
    elif choice == '3':
      update_post(current_user)
    elif choice == '4':
      delete_post(current_user)  
    elif choice == '5':
      return
    else:
      print("Invalid selection.")

def social_menu(current_user):
  while True:
    print('''
1.) Like Post
2.) Unlike Post
3.) View Liked Posts
4.) Follow user
5.) Unfollow user
6.) Go back
''')
    choice = input("Choose 1 - 5: ")
    if choice == '1':
      like_post(current_user)
    elif choice == '2':
      unlike_post(current_user)
    elif choice == '3':
      view_liked_posts(current_user)
    elif choice == '4':
      pass 
    elif choice == '5':
      pass
    elif choice == '6':
      return
    else:
      print("Invalid selection.")


def main():

  current_user = welcome_menu()

  if current_user:
    while True:
      print("""
--------------- Finstagram ----------------
1.) Manage Profile
2.) My Posts
3.) Social Features
""")
      choice = input("Choose 1 - 3: ")
      if choice == '1':
        user_menu(current_user)
      elif choice == '2':
        posts_menu(current_user)
      elif choice == '3':
        social_menu(current_user)
        pass
      else:
        print("Invalid selection.")

main()