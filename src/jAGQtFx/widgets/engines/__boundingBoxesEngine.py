# ==================================================================================
# src/jAGQtFx/widgets/canvas/engines/__boundingBoxLCManager.py
# ==================================================================================
from typing import Callable

# ==================================================================================
from PySide6.QtGui import QPen

# ==================================================================================
from ....contracts.widgets.__canvas import iCanvas
from ..canvas.__canvasBoundingBox import CanvasBoundingBox as BoundingBox


# ==================================================================================
class boundingBoxesEngine:    
    def __init__(self):
        self._boxes: dict[str, BoundingBox] = dict[str, BoundingBox]()        
        self._clipBoxes: dict[str, BoundingBox] = dict[str, BoundingBox]()
        self._selectedBoxes: list[str] = []

        self._callbacks: dict[str, list[Callable[[BoundingBox], None]]] = {
            "ON_ADD": list[Callable[[BoundingBox], None]](),
            "ON_REMOVE": list[Callable[[BoundingBox], None]](),
            "ON_UPDATE": list[Callable[[BoundingBox], None]](),
            "ON_SELECT": list[Callable[[BoundingBox], None]](),
            "ON_DESELECT": list[Callable[[BoundingBox], None]](),
        }

    def registerCallback(self, event: str, callback: Callable[[BoundingBox], None]):
        if event not in self._callbacks:
            raise ValueError(f"Event {event} is not supported. Supported events are: {list(self._callbacks.keys())}")                
        self._callbacks[event].append(callback)


    def addSelected(self, box: BoundingBox):
        if box.Id not in self._boxes:
            raise KeyError(f"Box with Id {box.Id} does not exist in the engine.")

        if box.Id not in self._selectedBoxes:            
            self._selectedBoxes.append(box.Id)        
            self._callback(box, "ON_SELECT")
    
    def removeSelected(self, box: BoundingBox):
        if box.Id not in self._boxes:
            raise KeyError(f"Box with Id {box.Id} does not exist in the engine.")
        
        if box.Id in self._selectedBoxes:
            self._selectedBoxes.remove(box.Id)
            self._callback(box, "ON_DESELECT")

    def add(self, box: BoundingBox, isSelected: bool = False):
        if box.Id not in self._boxes:            
            self._boxes.update({box.Id: box})

            self._callback(box, "ON_ADD")

            if isSelected:
                self.addSelected(box)

    def remove(self, box: BoundingBox):
        if box.Id in self._boxes:
            self._boxes.pop(box.Id)
            self._callback(box, "ON_REMOVE")
            del box

    def update(self, box: BoundingBox):
        if box.Id in self._boxes:
            self._boxes[box.Id] = box
            self._callback(box, "ON_UPDATE")

    def _callback(self, box: BoundingBox, cbKey: str):
        for callback in self._callbacks[cbKey]:
            callback(box)