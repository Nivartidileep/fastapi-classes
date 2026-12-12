#sync execution and asyc execution
#Sync  --> function waits for an operation 
#to finish
#Async --> can suspend while waiting for
#an awaitiable operation
"""import time 
def task(name):
    '''To illustrate basic execution'''
    time.sleep(2)
    print(name,"Completed")
task('Order for Dileep')
task('Order for sam')
task('Order for ballu')
task('Order for aman')"""
#Concurrent mechanism
"""
import asyncio
async def task(name):
    await asyncio.sleep(2)
    print(name,'Completed')

async def main():
    await asyncio.gather(task('Order:Dileep'),
                         task('Order:sam'),
                         task('Order:Aman'))
asyncio.run(main())
"""
#Use async def with non-blocking,awaiting libraries.. --> FASTAPI
# FASTAPI runs ordinary route functions,in a thread pool...
# Pydantic --> python data validation and serialization library

from fastapi import FastAPI
import uvicorn
#create an object
app = FastAPI(title='welcome to fastapi')
@app.get('/')
def home():
    return {'message':'welcome to journey of FASTAPI'} 
if __name__ == "__main__":
    uvicorn.run(app)