from fastapi import FastAPI
import uvicorn
from apis import category, product


app = FastAPI()

app.include_router(category.router)
app.include_router(product.router)



uvicorn.run(app)

