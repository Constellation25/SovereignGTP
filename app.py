from fastapi import FastAPI
app=FastAPI(title='SovereignGTP')
@app.get('/api/health')
def h(): return {'status':'ok','node':'SovereignGTP'}
