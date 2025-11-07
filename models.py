from sqlalchemy import create_engine, Integer, String, Float, ForeignKey, DateTime, Table, Column
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column, relationship
from datetime import datetime

Base = declarative_base()

engine = create_engine('sqlite:///socials.db')

Session = sessionmaker(bind=engine)
session = Session()

following = Table(
  'following',
  Base.metadata,
  Column('follower_id', Integer, ForeignKey('users.id')),
  Column('followed_id', Integer, ForeignKey('users.id'))
)

likes = Table(
  "likes",
  Base.metadata,
  Column('users_id', Integer, ForeignKey('users.id')),
  Column('posts_id', Integer, ForeignKey('posts.id'))
)

class Users(Base):
  __tablename__ = 'users'

  id: Mapped[int] = mapped_column(primary_key=True)
  username: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
  bio: Mapped[str] = mapped_column(String(40), nullable=False)
  created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(), nullable=False)
  email: Mapped[str] = mapped_column(String(360), nullable=False, unique=True)
  password: Mapped[str] = mapped_column(String(100), nullable=False)

  user_posts: Mapped[list['Posts']] = relationship('Posts', back_populates='user')
  liked_posts: Mapped[list['Posts']] = relationship('Posts', secondary=likes, back_populates='liked_by')
  
  #Self Referential Relationship attribute    
  following: Mapped[list['Users']] = relationship(
    'Users',
    secondary="following",
    primaryjoin="Users.id==following.c.follower_id",
    secondaryjoin="Users.id==following.c.followed_id",
    backref='followed_by'
  )

class Posts(Base):
  __tablename__ = "posts"

  id: Mapped[int] = mapped_column(primary_key=True)
  img: Mapped[str] = mapped_column(String(500), nullable=False)
  caption: Mapped[str] = mapped_column(String(500))
  location: Mapped[float] = mapped_column(Float, nullable=True)
  user_id : Mapped[int] = mapped_column(ForeignKey("users.id"))

  user: Mapped['Users'] = relationship('Users', back_populates='user_posts')
  liked_by: Mapped[list['Users']] = relationship('Users', secondary=likes, back_populates='liked_posts')

# Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)