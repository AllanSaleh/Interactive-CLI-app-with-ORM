from models import Posts, session

def show_my_posts(current_user):
  posts_list = current_user.user_posts
  
  if len(posts_list) > 0:
    for post in posts_list:
      print(f"\n-------------- Post {post.id} -------------")
      print(post.img)
      print(post.caption)
      print(post.location)

def create_post(current_user):
  img = input("Img URL: ")
  caption = input("Caption: ")
  location = float(input("Location"))

  new_post = Posts(img=img, caption=caption, location=location, user_id=current_user.id)
  session.add(new_post)
  session.commit()
  print("Post successfully created")

def update_post(current_user):
  show_my_posts(current_user) #Shows my posts as a menu to choose from

  choice = int(input("Select a post by Post Id: "))
  post_to_update = session.query(Posts).where(Posts.id == choice).first()

  if post_to_update and post_to_update.user_id == current_user.id:
    print(f"\n-------------- Post {post_to_update.id} -------------")
    print(post_to_update.img)
    print(post_to_update.caption)
    print(post_to_update.location)
    print("Make your changes, and  leave any values you with to keep blank: ")

    img = input("Img URL: ")
    caption = input("Caption: ")
    location = input("Location: ")

    if img: #Checking to see if they have us a value for img
      post_to_update.img = img
    if caption: 
      post_to_update.caption = caption
    if location: 
      post_to_update.location = location
    
    session.commit()

    print(f"\n-------------- Post {post_to_update.id} Updates -------------")
    print(post_to_update.img)
    print(post_to_update.caption)
    print(post_to_update.location)
  else:
    print("Invalid choice")
  

def delete_post(current_user):
  show_my_posts(current_user) #Shows my posts as a menu to choose from

  choice = int(input("Select a post by Post Id: "))
  post_to_delete = session.query(Posts).where(Posts.id == choice).first()

  if post_to_delete and post_to_delete.user_id == current_user.id:
    session.delete(post_to_delete)
    session.commit()
    print(f"Successfully deleted post: {choice}")
  else:
    print("Invalid choice")