from presennation.routers.book import book_router
from fastapi import FastAPI


app = FastAPI()

app.include_router(book_router)


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(
        'main:app', reload=True
    )