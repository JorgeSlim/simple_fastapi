from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import models
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# 1. READ (List all items)
@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    items = db.query(models.Item).all()
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={"items": items}
    )



# 2. CREATE
@app.post("/add")
def add(name: str = Form(...), description: str = Form(...), db: Session = Depends(get_db)):
    new_item = models.Item(name=name, description=description)
    db.add(new_item)
    db.commit()
    return RedirectResponse(url="/", status_code=303)



# 3. UPDATE (Using a POST redirect for simplicity in the UI)
@app.post("/update/{item_id}")
def update_item(item_id: int, name: str = Form(...), description: str = Form(...), db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if item:
        item.name = name
        item.description = description
        db.commit()
    return RedirectResponse(url="/", status_code=303)



# 4. DELETE
@app.get("/delete/{item_id}")
def delete(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    db.delete(item)
    db.commit()
    return RedirectResponse(url="/", status_code=303)