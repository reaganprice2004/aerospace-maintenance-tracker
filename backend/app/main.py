from fastapi import FastAPI

app = FastAPI(title='Aerospace Maintenance Tracker')

@app.get('/')
def root():
    return {'status': 'ok'}
