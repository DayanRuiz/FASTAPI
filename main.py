from fastapi import FastAPI
from routes import usuarios, transportistas
from auth.routes import router as auth_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ERP Logístico")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuarios.router)
app.include_router(transportistas.router)
app.include_router(auth_router)


@app.get("/")
def root():
    return {"message": "ERP Logístico API funcionando 🚀"}
