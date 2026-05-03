import asyncio
from typing import List, Dict

#list of books in the library
books: List[Dict] = [
    {"id": 1, "title": "Python Basics", "author": "John Doe", "available": True},
    {"id": 2, "title": "AI Intro", "author": "Jane Smith", "available": True}
]

# ENDPOINT 1: GET /books
async def get_books() -> List[Dict]:
    await asyncio.sleep(1)
    return books

# ENDPOINT 2: POST /borrow
async def borrow_book(user: str, book_id: int) -> str:
    await asyncio.sleep(1)
    for book in books:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                return f"{user} borrowed '{book['title']}'"
            else:
                return "Book already borrowed"
    return "Book not found"

# SIMULATE MULTIPLE USERS
async def main():
    print("All Books:")
    print(await get_books())

    print("\nSimulating multiple users borrowing:\n")

    results = await asyncio.gather(
        borrow_book("Manu", 1),
        borrow_book("Alex", 1)
    )

    for result in results:
        print(result)
#run the code
asyncio.run(main())