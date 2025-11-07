from models import Users, Posts, session

def like_post(current_user):
  all_posts = session.query(Posts).all()

  for post in all_posts:
    print(f"\n-------------- Post {post.id} -------------")
    print(post.img)
    print(post.caption)
    print(post.location)
  
  choice = int(input("choose a post to like by Post id: "))
  post_to_like = session.get(Posts, choice)
  if post_to_like not in current_user.liked_posts:
    current_user.liked_posts.append(post_to_like)
    session.commit()
    print(f"{current_user.username} liked post {post_to_like.id}")
  else:
    print("Failed ot like post")

def unlike_post(current_user):
  all_posts = session.query(Posts).all()

  for post in all_posts:
    print(f"\n-------------- Post {post.id} -------------")
    print(post.img)
    print(post.caption)
    print(post.location)
  
  choice = int(input("choose a post to unlike by Post id: "))
  post_to_unlike = session.get(Posts, choice)
  if post_to_unlike in current_user.liked_posts:
    current_user.liked_posts.remove(post_to_unlike)
    session.commit()
    print(f"{current_user.username} unliked post {post_to_unlike.id}")
  else:
    print("Failed ot like post")


def view_liked_posts(current_user):
  liked_posts = current_user.liked_posts

  print("============= MY LIKED POSTS ================")
  for post in liked_posts:
    print(f"\n-------------- Post {post.id} -------------")
    print(post.img)
    print(post.caption)
    print(post.location)
