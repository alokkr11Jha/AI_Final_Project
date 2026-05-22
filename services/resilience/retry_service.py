import asyncio 

class RetryService:
    
    async def execute(
        self,
        func,
        exception=(Exception,),
        retries=3,
        delay=1,
        *args,
        **kwargs
    ):
        for attempt in range(retries):
            try:
                return await func(*args,**kwargs)
            except exception as ex:
                if attempt==retries-1:
                    raise
                await asyncio.sleep(delay=delay)
                
    async def execute_stream(
        self,
        func,
        exception=(Exception,),
        retries=3,
        delay=1,
        *args,
        **kwargs
    ):
        for attempt in range(retries):
            try:
                async for chunk in func(*args,**kwargs):
                    yield chunk
                return
            except exception as ex:
                if attempt==retries-1:
                    raise
                wait_time= delay *(2 ** attempt)
                await asyncio.sleep(delay=wait_time)
             