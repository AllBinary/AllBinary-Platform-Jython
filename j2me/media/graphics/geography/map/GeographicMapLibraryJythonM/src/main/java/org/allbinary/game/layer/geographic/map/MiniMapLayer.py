# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
# package org.allbinary.game.layer.geographic.map

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
from ab.org.allbinary.media.graphics.geography.map.event.GeographicMapCellPositionEventListenerInterface import GeographicMapCellPositionEventListenerInterface


@java_inherited_overloads
class MiniMapLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryLayer, GeographicMapCellPositionEventListenerInterface))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("allBinaryTiledLayer", None)
        vars(self).setdefault("geographicMapCellPositionFactory", None)
        vars(self).setdefault("list_", None)
        vars(self).setdefault("basicColorList", None)
        vars(self).setdefault("positionList", None)
        vars(self).setdefault("animationInterface", None)

    def _init_fields(self):
        if "allBinaryTiledLayer" not in vars(self): self.allBinaryTiledLayer = None
        if "geographicMapCellPositionFactory" not in vars(self): self.geographicMapCellPositionFactory = None
        if "list_" not in vars(self): self.list_ = None
        if "basicColorList" not in vars(self): self.basicColorList = None
        if "positionList" not in vars(self): self.positionList = None
        if "animationInterface" not in vars(self): self.animationInterface = None
    

    @java_hints(geographicMapInterface="BasicGeographicMap", viewPosition="ViewPositionBase")
    def __init__(self, geographicMapInterface, viewPosition):
        MiniMapLayer._java_defaults(self)
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.animation.vector.CircleFilledAnimation import CircleFilledAnimation
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.event.GeographicMapCellPositionEventHandler import GeographicMapCellPositionEventHandler
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(MiniMapLayer, self).__init__(StringUtil.getInstance().EMPTY_STRING, Rectangle(PointFactory.getInstance().createXY(0, viewPosition.getY()), geographicMapInterface.getAllBinaryTiledLayer().getWidth(), geographicMapInterface.getAllBinaryTiledLayer().getHeight()), viewPosition)
        MiniMapLayer._init_fields(self)
        self.allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        self.geographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        self.animationInterface = CircleFilledAnimation(self.allBinaryTiledLayer.getCellWidth(), self.allBinaryTiledLayer.getCellHeight(), BasicColorFactory.getInstance().WHITE)
        self.list_ = BasicArrayListD()
        self.basicColorList = BasicArrayListD()
        self.positionList = BasicArrayListD()
        GeographicMapCellPositionEventHandler.getInstance().addListener(self)
        self.init()
    

    # throws Exception
    def init(self):
        self.allBinaryTiledLayer.setPosition(self.x, self.y, self.z)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    @java_hints(geographicMapCellPositionEvent="GeographicMapCellPositionEvent")
    def onRemoveGeographicMapCellPositionEvent(self, geographicMapCellPositionEvent):
        with self._lock:
            return MiniMapLayer.__dict__["_onRemoveGeographicMapCellPositionEvent_unlocked"].__get__(self, MiniMapLayer)(geographicMapCellPositionEvent)

    @java_hints(geographicMapCellPositionEvent="GeographicMapCellPositionEvent")
    def _onRemoveGeographicMapCellPositionEvent_unlocked(self, geographicMapCellPositionEvent):
        from ab.org.allbinary.graphics.color.ColorCompositeInterface import ColorCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.event.GeographicMapCellPositionEvent import GeographicMapCellPositionEvent
        colorCompositeInterface = geographicMapCellPositionEvent.getSource()
        index = self.list_.indexOf(colorCompositeInterface)
        if index >= 0:
            self.list_.removeAt(index)
            self.basicColorList.removeAt(index)
            self.positionList.removeAt(index)
    

    # throws Exception
    @java_hints(geographicMapCellPositionEvent="GeographicMapCellPositionEvent")
    def onGeographicMapCellPositionEvent(self, geographicMapCellPositionEvent):
        with self._lock:
            return MiniMapLayer.__dict__["_onGeographicMapCellPositionEvent_unlocked"].__get__(self, MiniMapLayer)(geographicMapCellPositionEvent)

    @java_hints(geographicMapCellPositionEvent="GeographicMapCellPositionEvent")
    def _onGeographicMapCellPositionEvent_unlocked(self, geographicMapCellPositionEvent):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.ColorCompositeInterface import ColorCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.event.GeographicMapCellPositionEvent import GeographicMapCellPositionEvent
        colorCompositeInterface = geographicMapCellPositionEvent.getSource()
        layerIndex = -1
        size = self.list_.size()
        nextColorCompositeInterface = None
        for index in range(0, size):
            nextColorCompositeInterface = self.list_.get(index)
            if nextColorCompositeInterface is colorCompositeInterface:
                layerIndex = index
                break
        geographicMapCellPosition = self.geographicMapCellPositionFactory.getInstance(geographicMapCellPositionEvent.getGeographicMapCellPosition())
        point = geographicMapCellPosition.getPoint()
        if layerIndex == -1:
            self.list_.add(colorCompositeInterface)
            basicColor = colorCompositeInterface.getBasicColorP()
            self.basicColorList.add(basicColor)
            self.positionList.add(point)
            layerIndex = (_jw if [_jw for _jw in (self.basicColorList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        else:
            self.positionList.set(layerIndex, point)
    

    @java_hints(graphics="Graphics")
    def paintDots(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        localPositionList = self.positionList
        localBasicColorList = self.basicColorList
        length = localPositionList.size()
        point = None
        basicColor = None
        index = length
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            point = localPositionList.get(index)
            basicColor = localBasicColorList.get(index)
            graphics.setColor(int(basicColor))
            self.animationInterface.setBasicColorP(basicColor)
            self.animationInterface.paintXY(graphics, point.getX() + self.x, point.getY() + self.y)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.allBinaryTiledLayer.paint(graphics)
        self.paintDots(graphics)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.animation.vector.CircleFilledAnimation import CircleFilledAnimation
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.ColorCompositeInterface import ColorCompositeInterface
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.event.GeographicMapCellPositionEvent import GeographicMapCellPositionEvent
# from org.allbinary.media.graphics.geography.map.event.GeographicMapCellPositionEventHandler import GeographicMapCellPositionEventHandler
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


