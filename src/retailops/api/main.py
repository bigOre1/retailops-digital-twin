from fastapi import FastAPI
from pydantic import BaseModel, Field
from retailops.optimization.staffing_optimizer import optimize_staffing, build_executive_summary
app=FastAPI(title='RetailOps Digital Twin API',version='0.1.0')
class OptimizationRequest(BaseModel):
    demand_per_hour:int=Field(default=70,ge=1,le=300)
    max_cashiers:int=Field(default=5,ge=1,le=10)
    max_machines:int=Field(default=8,ge=1,le=20)
@app.get('/')
def root(): return {'message':'RetailOps Digital Twin API is running'}
@app.post('/optimize')
def optimize(request:OptimizationRequest):
    df=optimize_staffing(request.demand_per_hour,max_cashiers=request.max_cashiers,max_machines=request.max_machines); best=df.iloc[0].to_dict()
    return {'recommended_configuration':best,'executive_summary':build_executive_summary(best),'top_5_scenarios':df.head(5).to_dict(orient='records')}
