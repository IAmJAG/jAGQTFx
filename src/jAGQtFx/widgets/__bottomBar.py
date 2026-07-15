# ==================================================================================
from PySide6.QtWidgets import (
    QBoxLayout,
    QFrame,
    QHBoxLayout,
    QPushButton,
    QSizePolicy,
    QSpacerItem,
    QWidget,
)

# ==================================================================================
from ..invoker import Invoker
from ..utilities import newLayout
from ..workflow import orderedWorkflow
from .__iComponent import iComponent


# ==================================================================================
@orderedWorkflow(["initializeInvoker", "setupUI"])
class BottomBar(QFrame, Invoker, iComponent):
    _WIDGET_NAME = "BOTTOM_BAR"

    def __init__(self, height=40, parent=None):
        super().__init__(parent)
        self.setObjectName(self._WIDGET_NAME)
        self.setFixedHeight(height)

    def setupUI(self):
        lLayout: QHBoxLayout = newLayout(QHBoxLayout, spacing=10, margins=(7, 3, 7, 3))
        spacer: QSpacerItem = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self._leftComponents: QWidget = QWidget()
        self._rightComponents: QWidget = QWidget()

        lLay: QBoxLayout = QBoxLayout(QBoxLayout.Direction.RightToLeft)
        lLay.setContentsMargins(0, 0, 0, 0)
        lLay.setSpacing(3)
        self._leftComponents.setLayout(lLay)

        lLay: QBoxLayout = QBoxLayout(QBoxLayout.Direction.LeftToRight)
        lLay.setContentsMargins(0, 0, 0, 0)
        lLay.setSpacing(3)
        self._rightComponents.setLayout(lLay)

        lLayout.addWidget(self._leftComponents)
        lLayout.addSpacerItem(spacer)
        lLayout.addWidget(self._rightComponents)
        self.setLayout(lLayout)

    def addComponent(self, component: iComponent, pos: int = 0):
        if pos == 0:
            self._leftComponents.layout().addWidget(component)

        else:
            self._rightComponents.layout().addWidget(component)

        self.update()

    def removeComponent(self, component: iComponent | QWidget | str):
        if isinstance(component, str):
            lFound: QWidget | None = None
            for lContainer in (self._leftComponents, self._rightComponents):
                lFound = lContainer.findChild(QWidget, component)
                if lFound is not None:
                    break
            component = lFound

        if component is None: return

        lParent = component.parent()
        if lParent is not None: 
            lParent.layout().removeWidget(component)
            
        component.setParent(None)
        component.deleteLater()
        self.update()

    def enableButtons(self, enable: bool = True):
        for lChild in self.children():
            if isinstance(lChild, QPushButton):
                lChild.setEnabled(enable)
