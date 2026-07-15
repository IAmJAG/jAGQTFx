# ==================================================================================
import inspect

# ==================================================================================
from functools import wraps
from queue import Queue

# ==================================================================================
from jAGFx.logger import debug
from jAGFx.workflow import workflowEngine as we

# ==================================================================================
from PySide6.QtCore import QCoreApplication, QObject, QThread, Signal, SignalInstance


# ==================================================================================
class workflowEngine(we):
    _signalAnchors: dict[SignalInstance, QObject] =  dict[SignalInstance, QObject]()

    @classmethod
    def createSignal(cls, *args: type) -> SignalInstance:
        lInvkr: Signal = Signal(*args)
        lInvkrObj: QObject = QObject()
        lSigIns: SignalInstance = lInvkr.__get__(lInvkrObj, None)
        cls._signalAnchors[lSigIns] = lInvkrObj

        return lSigIns

    # ==================================================================================
    @classmethod
    def getNewMethod(cls, methodName: str, _originalMethod: callable, methods: list[str], nextMethodName: str = None):
        def getInstanceSignal(instance) -> SignalInstance:
            if not hasattr(instance, "_chainSignal"):
                lChainSignal = cls.createSignal(object, str)
                lChainSignal.connect(cls.getCallNext(methods))
                setattr(instance, "_chainSignal", lChainSignal)

            return getattr(instance, "_chainSignal")

        def createInvoker(instance):
            lInvSig: Signal = Signal(callable, object, object, object)
            lInvoker: SignalInstance = lInvSig.__get__(instance, None)

            setattr(instance, "_invoker", lInvoker)

            def _invoke(*args, **kwargs):
                lFrame = inspect.currentframe()
                lCallerFrame = lFrame.f_back if lFrame else None
                lMemberName = lCallerFrame.f_code.co_name if lCallerFrame else None

                if not lMemberName or lMemberName.strip() == "" or not hasattr(instance, lMemberName):
                    raise AttributeError("No current method set or method does not exist.")

                lMember = getattr(instance, lMemberName)
                lReturnQueue: Queue = None

                if inspect.signature(lMember).return_annotation is not inspect.Signature.empty:
                    lReturnQueue = Queue(maxsize=1)

                lInvoker.emit(lMember, lReturnQueue, args, kwargs)

                if lReturnQueue:
                    try:
                        lResult = lReturnQueue.get(timeout=10)
                        return lResult

                    except Exception as e:
                        raise Exception(f"Error occur calling {lMemberName}") from e

            def _invokeRequired() -> bool:
                return QThread.currentThread() != QCoreApplication.instance().thread()

            setattr(instance, "invoke", _invoke)
            setattr(instance, "InvokeRequired", property(_invokeRequired))

            def _invSlot(member, retQueue: Queue, args, kwargs):
                if callable(member):
                    lResult = member(*args, **kwargs)
                    if retQueue: retQueue.put(lResult)
                    return

                raise TypeError(f"{member.__name__} is not callable.")

            lInvoker.connect(_invSlot)

        @wraps(_originalMethod)
        def newMethod(self, *args, **kwargs):
            if isinstance(self, QObject):
                if not hasattr(self, "InvokeRequired"):
                    createInvoker(self)

            if self.InvokeRequired:
                self.invoke(newMethod, *args, **kwargs)
                return

            lChainSignal: SignalInstance = getInstanceSignal(self)

            debug(f"-> Starting {methodName}...")
            lRet = _originalMethod(self, *args, **kwargs)
            debug(f"-> {methodName}: done")

            if nextMethodName:
                lChainSignal.emit(self, nextMethodName)
                return lRet

            else:
                debug("--- Chain complete. ---")
                lAnchor: QObject = cls._signalAnchors.get(lChainSignal, None)

                try:
                    lChainSignal.disconnect()

                except RuntimeError as re:
                    debug(re.args[0])
                    pass

                if lAnchor in cls._signalAnchors:
                    cls._signalAnchors.pop(lChainSignal, None)
                    lAnchor.deleteLater()

            return lRet

        return newMethod
