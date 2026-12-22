from fastapi import FastAPI 
from datetime import datetime, timezone

app = FastAPI( title="Dummy Login API", description="Simple FastAPI application to test Cloudflare Tunnel.", version="1.0.0" )

def get_response(method: str): return { "status": "success", "message": f"{method} API executed successfully", "method": method, "timestamp": datetime.now(timezone.utc).isoformat() }

@app.get("/") 
def home(): 
    return { "status": "success", "message": "Dummy Login API is running", "timestamp": datetime.now(timezone.utc).isoformat() }

@app.get("/api/login") 
def get_login():
    return get_response("GET")

@app.post("/api/login")
def create_login():
    return get_response("POST")

@app.patch("/api/login")
def update_login():
    return get_response("PATCH")

@app.delete("/api/login")
def delete_login():
    return get_response("DELETE")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
