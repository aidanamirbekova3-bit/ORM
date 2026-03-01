from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

engine = create_engine('sqlite:///library.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()


class Author(Base):
    __tablename__ = 'author'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)

    # Один автор => Много книг
    books = relationship("Book", back_populates="author")

    def __repr__(self):
        return f'<Author(name={self.name})>'

class Genre(Base):
    __tablename__ = 'genres'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)

    books = relationship("Book", back_populates="genre")

    def __repr__(self):
        return f'<Genre(name={self.name})>'

class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)

    author_id = Column(Integer, ForeignKey('author.id'))
    genre_id = Column(Integer, ForeignKey('genres.id'))

    # Обратная связь
    author = relationship("Author", back_populates="books")
    genre = relationship("Genre", back_populates="books")

    def __repr__(self):
        return f'<Book(title={self.title})>'


Base.metadata.create_all(engine)


author1 = Author(name='Stephen King')
author2 = Author(name='Isaac Asimov')

genre1 = Genre(name='Horror')
genre2 = Genre(name='Science Fiction')

book1 = Book(title='It', author=author1, genre=genre1)
book2 = Book(title='The Shining', author=author1, genre=genre1)
book3 = Book(title='Foundation', author=author2, genre=genre2)

session.add_all([author1, author2, genre1, genre2, book1, book2, book3])
session.commit()

books = session.query(Book).all()
print(f'книги {books}')

king_books = session.query(Book).join(Author).filter(Author.name == 'Stephen King').all()
print(king_books)
