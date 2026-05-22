from services.resilience.retry_service import RetryService
from config.settings import Settings
import time
from common.base_module import BaseModule

class CircuitOpenException(Exception):
    pass

class CircuitBreaker(BaseModule):
    
    def __init__(self,retry_service:RetryService):
        super().__init__()
        self.threshold_failure_count=int(Settings.MAX_FAILURE_COUNT)
        self.recovery_timeout=int(Settings.RECOVERY_TIMEOUT)
        self.retry_service=retry_service
        self.current_failure_count=0
        self.state="CLOSED"
        self.last_failure_time=None
    
    def is_open(self):
        return self.state=="OPEN"
    
    def reset(self):
        self.last_failure_time=None
        self.current_failure_count=0
        self.state="CLOSED"
    
    def record_failure(self):
        self.current_failure_count+=1
        self.last_failure_time=time.time()
        if self.current_failure_count>=self.threshold_failure_count:
            self.state="OPEN"
    
    def should_attempt_reset(self):
        if not self.last_failure_time:
            return False
        elapsed_time=(time.time()- self.last_failure_time)
        return elapsed_time>=self.recovery_timeout
    
    async def execute_stream(
        self,
        func,
        exception=(Exception,),
        retries=3,
        delay=3,
        *args,
        **kwargs
    ):
        if self.state=="OPEN":
            if self.should_attempt_reset():
                self.state="HALF_OPEN"
            else:
                raise CircuitOpenException("Circuit is Open")
        try:
            async for chunk in self.retry_service.execute_stream(func,exception,retries,delay,*args,**kwargs):
                yield chunk
            self.reset()
            
        except exception as ex:
            self.logger.info(f"System Recorded Failure with exception as {ex}")
            self.record_failure()
            raise ex