from sqlalchemy import create_engine, String, Integer, Boolean, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from typing import Optional

# Setup database engine
engine = create_engine("sqlite:///contact.db", echo=False)

class Base(DeclarativeBase):
    pass

class Contact(Base):
    __tablename__ = "contacts"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(200), nullable=False)
    last_name: Mapped[str] = mapped_column(String(200), nullable=False) 
    email: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    phone: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    favorite: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

# Re-create tables freshly for this demo execution
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

# ==========================================
# IMPLEMENTED FUNCTIONS
# ==========================================

def add_contact(first_name: str, last_name: str, email: str, phone: int = None):
    """Create a new contact and save it to the database with favorite defaulting to False."""
    with Session(engine) as session:
        contact = Contact(first_name=first_name, last_name=last_name, email=email, phone=phone)
        session.add(contact)
        session.commit()
        session.refresh(contact)
        return contact

def list_contacts():
    """Retrieve all contacts sorted by last name."""
    with Session(engine) as session:
        # Appending .order_by before fetching all records
        return session.query(Contact).order_by(Contact.last_name.asc()).all()

def find_contact(email: str):
    """Find a single contact by email."""
    with Session(engine) as session:
        # Changed from session.get because email is not the primary key
        return session.query(Contact).filter_by(email=email).first()

def update_phone(email: str, new_phone: int):
    """Update phone number using email as the identifier."""
    with Session(engine) as session:
        contact = session.query(Contact).filter_by(email=email).first()
        if contact is None:
            print(f"Contact {email} not found!")
            return None
        
        old_phone = contact.phone
        contact.phone = new_phone
        session.commit()
        print(f"Updated {contact.first_name}'s phone: {old_phone} -> {new_phone}")
        return contact

def toggle_favorite(email: str):
    """Flip favorite status (True ↔ False) using email as the identifier."""
    with Session(engine) as session:
        contact = session.query(Contact).filter_by(email=email).first()
        if contact is None:
            print(f"Contact {email} not found!")
            return None
        
        old_status = contact.favorite
        contact.favorite = not old_status  # Performs the flip
        session.commit()
        print(f"Toggled favorite for {contact.first_name}: {old_status} -> {contact.favorite}")
        return contact

def delete_contact(email: str):
    """Remove a contact from the database using email as the identifier."""
    with Session(engine) as session:
        contact = session.query(Contact).filter_by(email=email).first()
        if contact is None:
            print(f"Contact {email} not found!")
            return False
        
        session.delete(contact)
        session.commit()
        print(f"Deleted contact: {contact.first_name} {contact.last_name} ({email})")
        return True

# ==========================================
# DEMONSTRATION WORKFLOW
# ==========================================
if __name__ == "__main__":
    print("--- Adding 5+ Contacts ---")
    add_contact("John", "Stewart", "john@con.co", 258741369)
    add_contact("Alice", "Smith", "alice@example.com", 5551234)
    add_contact("Bob", "Adams", "bob@example.com", 5555678)
    add_contact("Charlie", "Brown", "charlie@peanuts.com")
    add_contact("Diana", "Prince", "diana@themyscira.gov", 7777777)
    add_contact("Evan", "Wright", "evan@wright.net", 4443332)

    print("\n--- Listing Contacts (Sorted by Last Name) ---")
    for c in list_contacts():
        print(f" - {c.last_name}, {c.first_name} | Email: {c.email} | Phone: {c.phone} | Fav: {c.favorite}")

    print("\n--- Finding a Contact ---")
    found = find_contact("alice@example.com")
    if found:
        print(f"Found: {found.first_name} {found.last_name}")

    print("\n--- Updating Phone Number ---")
    update_phone("john@con.co", 999999999)

    print("\n--- Toggling Favorite Status ---")
    toggle_favorite("bob@example.com")
    toggle_favorite("bob@example.com") # Toggling it back to False
    toggle_favorite("charlie@peanuts.com") # Toggling to True

    print("\n--- Deleting One Contact ---")
    delete_contact("alice@example.com")

    print("\n--- Listing Contacts Final Check ---")
    for c in list_contacts():
        print(f" - {c.last_name}, {c.first_name} | Email: {c.email} | Phone: {c.phone} | Fav: {c.favorite}")