from __future__ import annotations
from dataclasses import dataclass
import random, numpy as np, simpy
@dataclass
class SimulationResult:
    cashiers:int; self_checkout_machines:int; demand_per_hour:int; avg_wait_minutes:float; p90_wait_minutes:float; throughput:int; cashier_utilization:float; self_checkout_utilization:float
class CheckoutSimulation:
    def __init__(self,cashiers:int,self_checkout_machines:int,demand_per_hour:int,simulation_minutes:int=480,seed:int=42):
        if cashiers<1 or self_checkout_machines<1 or demand_per_hour<1: raise ValueError('invalid scenario inputs')
        self.cashiers=cashiers; self.self_checkout_machines=self_checkout_machines; self.demand_per_hour=demand_per_hour; self.simulation_minutes=simulation_minutes; self.seed=seed
        self.wait_times=[]; self.cashier_busy_time=0.0; self.self_checkout_busy_time=0.0; self.throughput=0
    def _arrivals(self,env,cashier,self_checkout):
        cid=0; mean_interarrival=60/self.demand_per_hour
        while env.now<self.simulation_minutes:
            yield env.timeout(random.expovariate(1.0/mean_interarrival)); cid+=1; env.process(self._customer(env,cid,cashier,self_checkout))
    def _customer(self,env,cid,cashier,self_checkout):
        basket=max(1,int(np.random.gamma(3.0,7.0))); choose_self=(basket<=20 and len(self_checkout.queue)<=len(cashier.queue)+2)
        resource=self_checkout if choose_self else cashier; queued_at=env.now
        with resource.request() as req:
            yield req; wait=env.now-queued_at; self.wait_times.append(wait)
            if choose_self:
                service=max(1.0, random.normalvariate(4.8+basket*.08,1.2)); self.self_checkout_busy_time+=service
            else:
                service=max(1.0, random.normalvariate(3.2+basket*.05,.8)); self.cashier_busy_time+=service
            yield env.timeout(service); self.throughput+=1
    def run(self)->SimulationResult:
        random.seed(self.seed); np.random.seed(self.seed); env=simpy.Environment(); cashier=simpy.Resource(env,capacity=self.cashiers); selfc=simpy.Resource(env,capacity=self.self_checkout_machines)
        env.process(self._arrivals(env,cashier,selfc)); env.run(until=self.simulation_minutes); waits=np.array(self.wait_times) if self.wait_times else np.array([0.0])
        return SimulationResult(self.cashiers,self.self_checkout_machines,self.demand_per_hour,round(float(waits.mean()),2),round(float(np.percentile(waits,90)),2),int(self.throughput),round(min(100,self.cashier_busy_time/(self.cashiers*self.simulation_minutes)*100),2),round(min(100,self.self_checkout_busy_time/(self.self_checkout_machines*self.simulation_minutes)*100),2))
def run_scenario(cashiers:int,self_checkout_machines:int,demand_per_hour:int,seed:int=42)->SimulationResult:
    return CheckoutSimulation(cashiers,self_checkout_machines,demand_per_hour,seed=seed).run()
