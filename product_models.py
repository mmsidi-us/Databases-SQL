from sqlalchemy import create_engine, String, Float, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from typing import Optional

# --- Engine: connects to the correct SQLite database file ---
engine = create_engine(
    "sqlite:///product_catalog.db",
    echo=True  # Prints the SQL that SQLAlchemy generates (great for learning!)
)

# --- Base class: all models inherit from this ---
class Base(DeclarativeBase):
    pass

# --- Models Definition ---
class Category(Base):
    __tablename__ = "categories"  # Plural is a standard convention for tables

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    description: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    def __repr__(self) -> str:
        return f"Category(id={self.id}, name='{self.name}', description='{self.description}')"
    
class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    in_stock: Mapped[bool] = mapped_column(Boolean, default=True)
    category_name: Mapped[str] = mapped_column(String(100), nullable=False)

    def __repr__(self) -> str:
        return f"Product(id={self.id}, name='{self.name}', price={self.price}, in_stock={self.in_stock}, category_name='{self.category_name}')"

# Create the tables in the database
Base.metadata.create_all(engine)
print("\nTables created successfully!")

# --- Using a session to seed and query data ---
with Session(engine) as session:
    
    # Check if data already exists to avoid crashes on duplicate runs
    if session.query(Category).count() == 0:
        print("\n=== Inserting Sample Data ===")
        
        # 1. Insert 3 categories (IDs are handled automatically)
        electronics = Category(name="Electronics", description="Gadgets and devices")
        books = Category(name="Books", description="Technical and fiction books")
        home = Category(name="Home & Kitchen", description="Kitchen appliances")
        
        session.add_all([electronics, books, home])
        session.commit()  # Save categories first
        
        # 2. Insert 6 products across those categories
        p1 = Product(name="Mechanical Keyboard", price=89.99, in_stock=True, category_name="Electronics")
        p2 = Product(name="Wireless Mouse", price=19.99, in_stock=False, category_name="Electronics")
        p3 = Product(name="Python Guide", price=34.99, in_stock=True, category_name="Books")
        p4 = Product(name="SQL Masterclass", price=55.00, in_stock=True, category_name="Books")
        p5 = Product(name="Coffee Maker", price=120.00, in_stock=True, category_name="Home & Kitchen")
        p6 = Product(name="Air Fryer", price=45.50, in_stock=True, category_name="Home & Kitchen")
        
        session.add_all([p1, p2, p3, p4, p5, p6])
        session.commit()  # Save products
        print("Data inserted successfully!")

# --- Queries (Separate sessions can be used or combined) ---
with Session(engine) as session:
    
    # Query 1: Print all categories
    print("\n=== All Categories ===")
    categories = session.query(Category).all()
    for category in categories:
        print(f"  {category}")

    # Query 2: Print all products that are in stock
    print("\n=== Products In Stock ===")
    in_stock_products = session.query(Product).filter(Product.in_stock == True).all()
    for product in in_stock_products:
        print(f"  {product}")

    # Query 3: Print all products with a price under $50
    print("\n=== Products Under $50 ===")
    cheap_products = session.query(Product).filter(Product.price < 50.00).all()
    for product in cheap_products:
        print(f"  {product}")