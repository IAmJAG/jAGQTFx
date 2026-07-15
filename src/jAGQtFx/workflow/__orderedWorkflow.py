# ==================================================================================
from typing import Type, TypeVar

# ==================================================================================
from .__engine import workflowEngine

# ==================================================================================
T = TypeVar("T")

# ==================================================================================
def orderedWorkflow(methods: list[str], engine: Type[workflowEngine] = workflowEngine):
    def decorator(cls: Type[T]) -> Type[T]:
        return engine.apply(cls, methods)

    return decorator
