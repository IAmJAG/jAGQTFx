# ==================================================================================
# src/jAGQtFx/invoker/__Invoker.py
# ==================================================================================
import inspect

# ==================================================================================
from queue import Queue

# ==================================================================================
from jAGFx.exceptions import jAGException
from jAGFx.utilities import getCallableFromFrame, getCallersFrame

# ==================================================================================
from PySide6.QtCore import QCoreApplication, QThread, Signal


# ==================================================================================
class Invoker:
    Invoker: Signal = Signal(callable, Queue, object, object, object)
    def __init__(self):
        super().__init__()

    def initializeInvoker(self):
        if self.InvokeRequired:
            return self.invoke()
        
        def _invoker(member: callable, retQueue: Queue, args, kwargs):            
            if callable(member):
                lResult = member(*args, **kwargs)
                if retQueue:
                    retQueue.put(lResult)
                return

            raise TypeError(f"{member.__name__} is not callable.")

        self.Invoker.connect(_invoker)

    @property
    def InvokeRequired(self) -> bool:
        return QThread.currentThread() != QCoreApplication.instance().thread()

    def invoke(self, *args, **kwargs):        
        membersFrame = getCallersFrame(inspect.currentframe().f_back)
        member = getCallableFromFrame(membersFrame)

        isProperty = isinstance(member, property)
        if isProperty:
            if len(args) + len(kwargs) > 0:                
                member = member.fset                                
            else:            
                member = member.fget 

        if isProperty and member is None:
            raise AttributeError(f"Property {member.__name__} does not have a getter or setter.")

        lSig = inspect.signature(member)
        lAnn = lSig.return_annotation

        if isProperty:
            if len(args) > 0:                
                lKeys = list(lSig.parameters.keys())
                for i in range(len(args)):
                    kwargs[lKeys[i+1]] = args[i]                
                kwargs["self"] = self
                args = ()

        lReturnQueue: Queue = None
        if lSig.return_annotation is not inspect.Signature.empty:
            if isinstance(lAnn, dict) and lAnn.get("returns") is not None:
                lReturnQueue = Queue(maxsize=1)

        self.Invoker.emit(member, lReturnQueue, args, kwargs)

        if lReturnQueue:
            try:
                lResult = lReturnQueue.get(timeout=10)
                return lResult

            except Exception as e:
                raise jAGException(f"Error occur calling {member.__qualname__}") from e
