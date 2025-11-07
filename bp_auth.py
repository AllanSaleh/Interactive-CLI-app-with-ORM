from models import Users, session #Need the User model to create users
# need the session to add users to our db

def register_user(user_data):
  '''this function will recieve a dictionary called user_data
  and will create a User object from this data and store the object to the db
  user_data = {
    username: str
    bio: str
    email: str
    password: str
  }

  return new_user object on success
  return none on failure
  '''
  try:
    # new_user = Users(username = user_data['username'], bio = user_data['bio'], email=user_data['email'],password=user_data["password"])
    new_user = Users(**user_data)
    session.add(new_user)
    session.commit()
    print("User successfully created")
    return new_user
  except Exception as e:
    print("An error occurred while trying to create the user")
    print(e)
    return None


def login(user_credentials):
  """Takes in a dictionary user_credentials
  searches for a user given the email
  evaluate if the user's password is the same as the password given
  else return invalid login
  
  user_credentials = {
    email:str,
    password: str
  }
  """

  try:
    user = session.query(Users).where(Users.email == user_credentials['email']).first() #Trying to find a user with this email
    if user and user.password == user_credentials['password']:
      print(f"Successfully logged in {user.username}")
      return user
    else:
      print("Invalid email or password")
      return None
  except Exception as e:
    print("An error occurred while trying to log you in.")
    print(e)
    return None