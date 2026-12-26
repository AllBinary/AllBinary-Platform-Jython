# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot 
#   
# Generated Code Do Not Modify
# package org.allbinary.game.input.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.building.event.BuildingEventListenerInterface import BuildingEventListenerInterface
from ab.org.allbinary.layer.event.ScrollMapEventListenerInterface import ScrollMapEventListenerInterface


class VisibleCellPositionsSingleton(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BuildingEventListenerInterface, ScrollMapEventListenerInterface))
    instance = None

    def _init_fields(self):
        from ab.javax.microedition.lcdui.game.SimpleTiledLayer import SimpleTiledLayer
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.stationaryVisibleCellPositions = NullUtil.getInstance().NULL_SHORT_ARRAY_ARRAY
        self.visibleCellPositions = NullUtil.getInstance().NULL_SHORT_ARRAY_ARRAY
        self.currentlyVisibleCellPositions = NullUtil.getInstance().NULL_SHORT_ARRAY_ARRAY
        self.ALL_VISIBLE_TILEDLAYER = SimpleTiledLayer(0, 0, 0, 0)
        self.simpleTiledLayer = self.ALL_VISIBLE_TILEDLAYER
        self.paintSimpleTiledLayer = self.ALL_VISIBLE_TILEDLAYER
        if "currentIndex" not in vars(self): self.currentIndex = 0
    

    @staticmethod
    def getInstance():
        return VisibleCellPositionsSingleton.instance
    

    def __init__(self):
        from ab.org.allbinary.game.layer.building.event.LocalPlayerBuildingEventHandler import LocalPlayerBuildingEventHandler
        from ab.org.allbinary.layer.event.ScrollMapEventHandler import ScrollMapEventHandler
        VisibleCellPositionsSingleton._init_fields(self)
        LocalPlayerBuildingEventHandler.getInstance().addListenerInterface(self)
        ScrollMapEventHandler.getInstance().addListenerInterface(self)
    

    @java_hints(simpleTiledLayer="SimpleTiledLayer")
    def init(self, simpleTiledLayer):
        from ab.javax.microedition.lcdui.game.SimpleTiledLayer import SimpleTiledLayer
        self.paintSimpleTiledLayer = self.ALL_VISIBLE_TILEDLAYER
        self.currentIndex = 0
        rows = simpleTiledLayer.getRows()
        columns = simpleTiledLayer.getColumns()
        self.stationaryVisibleCellPositions = [[0] * (columns) for _ in range(rows)]
        self.visibleCellPositions = [[0] * (columns) for _ in range(rows)]
        self.currentlyVisibleCellPositions = [[0] * (columns) for _ in range(rows)]
        self.setSimpleTiledLayer(simpleTiledLayer)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    @java_hints(event="RTSLayerEvent")
    def onBuildingEvent(self, event):
        from ab.org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
        self.paintSimpleTiledLayer = self.simpleTiledLayer
    

    # throws Exception
    @java_hints(scrollMapEvent="ScrollMapEvent")
    def onMoveEvent(self, scrollMapEvent):
        from ab.org.allbinary.layer.event.ScrollMapEvent import ScrollMapEvent
        self.move(scrollMapEvent.getDx(), scrollMapEvent.getDy())
    

    @java_hints(list_="BasicArrayList")
    def addStationaryCellPositions(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            cellPosition = list_.get(index)
            self.stationaryVisibleCellPositions[cellPosition.getRow()][cellPosition.getColumn()] += 1
    

    @java_hints(list_="BasicArrayList")
    def removeStationaryCellPositions(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            cellPosition = list_.get(index)
            self.stationaryVisibleCellPositions[cellPosition.getRow()][cellPosition.getColumn()] -= 1
    

    def update(self):
        if self.currentIndex == 0:
            temp = self.currentlyVisibleCellPositions
            self.currentlyVisibleCellPositions = self.visibleCellPositions
            self.visibleCellPositions = temp
            for index in range((_jw if [_jw for _jw in (len(self.visibleCellPositions) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                for index2 in range((_jw if [_jw for _jw in (len(self.visibleCellPositions[0]) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                    self.visibleCellPositions[index][index2] = self.stationaryVisibleCellPositions[index][index2]
        self.currentIndex = self.currentIndex + 1 if self.currentIndex != 2147483647 else -2147483648
        if self.currentIndex > 10:
            self.currentIndex = 0
    

    def shouldProcess(self):
        if self.currentIndex == 0:
            return True
        else:
            return False
    

    @java_hints(list_="BasicArrayList")
    def addCellPositions(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            cellPosition = list_.get(index)
            self.visibleCellPositions[cellPosition.getRow()][cellPosition.getColumn()] += 1
    

    @java_hints(cellPosition="CellPosition")
    def isVisible(self, cellPosition):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        if self.visibleCellPositions[cellPosition.getRow()][cellPosition.getColumn()] > 0:
            return True
        else:
            return False
    

    @java_hints(dx="int", dy="int")
    def move(self, dx, dy):
        self.getSimpleTiledLayer().moveDXY(dx, dy)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.paintSimpleTiledLayer.paint(graphics, self.currentlyVisibleCellPositions)
    

    @java_hints(simpleTiledLayer="SimpleTiledLayer")
    def setSimpleTiledLayer(self, simpleTiledLayer):
        from ab.javax.microedition.lcdui.game.SimpleTiledLayer import SimpleTiledLayer
        self.simpleTiledLayer = simpleTiledLayer
    

    def getSimpleTiledLayer(self):
        from ab.javax.microedition.lcdui.game.SimpleTiledLayer import SimpleTiledLayer
        return self.simpleTiledLayer
# from javax.microedition.lcdui.game.SimpleTiledLayer import SimpleTiledLayer
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
# from org.allbinary.game.layer.building.event.LocalPlayerBuildingEventHandler import LocalPlayerBuildingEventHandler
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.layer.event.ScrollMapEvent import ScrollMapEvent
# from org.allbinary.layer.event.ScrollMapEventHandler import ScrollMapEventHandler
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings


def _VisibleCellPositionsSingleton_instance():
    return VisibleCellPositionsSingleton()

lazy_static(VisibleCellPositionsSingleton, "instance", _VisibleCellPositionsSingleton_instance)

