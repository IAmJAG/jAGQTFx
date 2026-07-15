# ==================================================================================
# src/jAGQtFx/utilities/__layout.py
# ==================================================================================
from PySide6.QtCore import QObject
from PySide6.QtWidgets import (
    QBoxLayout,
    QFormLayout,
    QGridLayout,
    QLayout,
    QLayoutItem,
    QStackedLayout,
    QWidget,
)


# ==================================================================================
def transferLayoutContents(_oldLayout: QLayoutItem, _newlayout: QBoxLayout):
    """
    Transfers all widgets and nested layouts from the old layout item's contents
    to the new layout, then deletes the old layout container.

    NOTE: This is designed for QBoxLayout family insertions.
    """

    lOldLayout: QLayout = _oldLayout.layout()
    if lOldLayout is None:
        return
    
    while lOldLayout.count():
        item = lOldLayout.takeAt(0)

        if item.widget():
            _newlayout.addWidget(item.widget(), item.widget().sizePolicy().horizontalStretch())

        elif item.layout():
            if isinstance(_newlayout, QBoxLayout):
                _newlayout.addLayout(item.layout(), _newlayout.stretch(0))

            else:
                _newlayout.addLayout(item.layout())

        elif item.spacerItem():
            _newlayout.addItem(item)

    if isinstance(lOldLayout, QObject):
        lOldLayout.deleteLater()

    del lOldLayout

# ==================================================================================
def findReplace(_layout: QBoxLayout, _oldLayout: QLayout, _value) -> bool:
    if isinstance(_layout, (QGridLayout, QFormLayout, QStackedLayout)):
        warning("Can't handle QGridLayout, QFormLayout, QStackedLayout at the moment.")
        return False

    lTargetIndex: int = -1
    lNestedLayout: list[QBoxLayout] = []
    for i in range(_layout.count()):
        lLayoutItem: QLayout = _layout.itemAt(i).layout()
        if isinstance(lLayoutItem, QLayout):
            if lLayoutItem == _oldLayout:
                lTargetIndex = i
                break
            lNestedLayout.append(lLayoutItem)

    if lTargetIndex >= 0:
        lStretch: int = _layout.stretch(lTargetIndex)
        transferLayoutContents(_layout.takeAt(lTargetIndex), _value)

        _layout.insertLayout(lTargetIndex, _value, lStretch)
        return True

    else:
        for layout in lNestedLayout:
            if findReplace(layout, _value): return True

        return False

# ==================================================================================
def GetWidgetsParentLayout(wid: QWidget, layout: QBoxLayout = None) -> QBoxLayout:
    if not isinstance(wid, QWidget):
        raise TypeError(f"Expecting QWidget got {type(wid).__name__}")

    if layout is None:
        lParent: QWidget = wid.parent()
        if not lParent.layout():
            raise Exception("Parent layout not avaialable.")

        layout = lParent.layout()

    for i in range(layout.count()):
        lItem = layout.itemAt(i)

        if lItem.widget() == wid:
            return layout

        if lItem.layout() is not None:
            return GetWidgetsParentLayout(wid, lItem.layout())

    return None

# ==================================================================================
def findLayoutByName(layout: QBoxLayout, name: str) -> QBoxLayout:
    if layout is not None:
        if hasattr(layout, "objectName"):
            if layout.objectName().lower().strip() == name.lower().strip():
                return layout

    if isinstance(layout, QLayout):
        lResult = None
        if hasattr(layout, "count"):
            for i in range(layout.count()):
                lResult = findLayoutByName(layout.itemAt(i), name)
                if lResult is not None:
                    break
    else:
        raise ValueError(f"Invalid parameter 'layout'. Expected QBoxlayout or subclass of QBoxlayoutgot {type(layout).__name__}")

    return lResult

# ==================================================================================
def newLayout(layout: type[QLayout], spacing=0, margins=(0, 0, 0, 0)) -> QLayout:
    lLayout = layout()
    lLayout.setContentsMargins(*margins)
    lLayout.setSpacing(spacing)    
    return lLayout