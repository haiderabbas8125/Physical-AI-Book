from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(api_key="AIzaSyCAtkzyXdoP7YJ71LSUhg8QjaknFSoAZZI")

class ProcessRequest(BaseModel):
    content: str
    action: str
    background: str = "Beginner"

@app.post("/process")
async def process_text(req: ProcessRequest):
    try:
        if req.action == "translate":
            prompt = f"Translate the following Physical AI text into Urdu: {req.content}"
        else:
            prompt = f"Explain this Physical AI concept for someone with a {req.background} background: {req.content}"
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )
        return {"result": response.choices[0].message.content}
    except Exception as e:
        return {"result": f"Error: {str(e)}"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)