import os
from typing import List, Optional
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from google.genai import types

app = FastAPI(
    title="Nautix Maritime Systems API",
    description="Autonomous AI-driven document audit and remediation engine",
    version="1.0.0"
)

# Enable CORS for Lovable frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def validate_iso6346_container(container_id: str) -> bool:
    """Validates 11-character ISO 6346 container check digit."""
    if not container_id or len(container_id) != 11:
        return False
    
    container_id = container_id.upper()
    char_map = {
        'A': 10, 'B': 12, 'C': 13, 'D': 14, 'E': 15, 'F': 16, 'G': 17, 'H': 18, 'I': 19,
        'J': 20, 'K': 21, 'L': 23, 'M': 24, 'N': 25, 'O': 26, 'P': 27, 'Q': 28, 'R': 29,
        'S': 30, 'T': 31, 'U': 32, 'V': 34, 'W': 35, 'X': 36, 'Y': 37, 'Z': 38
    }
    for i in range(10):
        char_map[str(i)] = i
        
    total_sum = 0
    for i in range(10):
        char = container_id[i]
        if char not in char_map:
            return False
        total_sum += char_map[char] * (2 ** i)
        
    calculated_check_digit = (total_sum % 11) % 10
    actual_check_digit = int(container_id[10])
    
    return calculated_check_digit == actual_check_digit

@app.get("/")
def read_root():
    return {"status": "online", "system": "Nautix Maritime Systems API v1.0"}