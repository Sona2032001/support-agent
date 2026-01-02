from fastapi import FastAPI
import os
from dotenv import load_dotenv
from models import TicketCreate, Ticket
from services import AIService

load_dotenv()

#if os.getenv()
aiservice = AIService()




app = FastAPI(title="AI APP")

@app.get("/health")
def health():
    return {"msg":"backend is running"}


tickets_db=[]

@app.post("/tickets")
def tickets(ticket: TicketCreate):
    tickets_id = len(tickets_db) + 1

    prompt=f"""
    you are a support agent, given a problem by user you should answer it
    politely , clearly and consisely.
    title: {tickets.title}
    description : {tickets.description}
"""

    response = aiservice.generate_reply(prompt)

    new_ticket=Ticket(
        title=tickets.title,
        description=tickets.description,
        id=tickets_id,
        ai_reply=response
    )
    tickets_db.append(new_ticket)
    return {
        "msg":"Ticket created succesfully",
        "ticket":new_ticket
    }

@app.get("/tickets")
def tickets():
    return tickets_db