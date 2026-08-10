from fastapi import FastAPI
app=FastAPI(title="harshiniChowdary")
@app.get("/")
def read_root():
    return {"Hello":"world"}
@app.get("/batch")
def read_name():
    return{"name":"batch 55B"}
