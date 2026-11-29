import os
import secrets
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from rag_tools import search_university_knowledge
app = FastAPI()
class Query(BaseModel):
    query: str

@app.post('/search')
def search(body: Query, x_api_key: str = Header(default='')):
    key = os.getenv('RAG_API_KEY','')
    if not key or not secrets.compare_digest(x_api_key,key):
        raise HTTPException(401,'Unauthorized')
    if not 1 <= len(body.query.strip()) <= 1000:
        raise HTTPException(400,'Invalid query length')
    return {'context': search_university_knowledge.invoke({'query':body.query})}
