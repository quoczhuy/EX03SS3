from fastapi import FastAPI
app=FastAPI()

books = [
    {"id": 1, "title": "C++ Basic", "category": "programming", "year": 2020, "is_available": True},
    {"id": 2, "title": "JS Advanced", "category": "web", "year": 2021, "is_available": False},
    {"id": 3, "title": "SQL Database", "category": "database", "year": 2019, "is_available": True},
    {"id": 4, "title": "Network Design", "category": "network", "year": 2022, "is_available": True},
    {"id": 5, "title": "Web Security", "category": "web", "year": 2022, "is_available": False},
    {"id": 6, "title": "FastAPI Basic", "category": "web", "year": 2023, "is_available": True}
]

@app.get("books/statistics")
def get_statistics():
    available_books=[]
    borrowed_books = []
    total_books= len(books)
    for b in books:
        if b["is_available"]== True:
            available_books +=1
        else:
            borrowed_books +=1
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

# 2. API lấy thể loại không trùng lặp
@app.get("/books/categories")
def get_categories():
    # Dùng set để lọc trùng, sau đó chuyển về list
    unique_categories = list({b['category'] for b in books})
    return {"categories": unique_categories}

# 3. API lấy sách mới nhất
@app.get("/books/latest")
def get_latest_book():
    if not books:
        return {"message": "No books available"}
    latest_book = max(books, key=lambda x: x['year'])
    return latest_book