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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput


@java_inherited_overloads
class ScrollMapPlayerGameInput(PlayerGameInput):
    def _java_defaults(self):
        vars(self).setdefault("inputProcessorArray", None)
        vars(self).setdefault("border", 0)
        vars(self).setdefault("inputList", None)
        vars(self).setdefault("isSingleKeyProcessing", False)
        vars(self).setdefault("geographicMapInterface", None)
        vars(self).setdefault("maxBottom", 0)
        vars(self).setdefault("maxRight", 0)
        vars(self).setdefault("scrollMapEvent", None)

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.layer.event.ScrollMapEvent import ScrollMapEvent
        self.inputProcessorArray = [None] * (InputFactory.getInstance().MAX)
        self.border = 150
        if "inputList" not in vars(self): self.inputList = None
        self.isSingleKeyProcessing = Features.getInstance().isFeature(InputFeatureFactory.getInstance().SINGLE_KEY_REPEAT_PRESS) or Features.getInstance().isFeature(InputFeatureFactory.getInstance().SINGLE_KEY_PRESS)
        if "geographicMapInterface" not in vars(self): self.geographicMapInterface = None
        if "maxBottom" not in vars(self): self.maxBottom = 0
        if "maxRight" not in vars(self): self.maxRight = 0
        self.scrollMapEvent = ScrollMapEvent(self)
    

    @java_hints(geographicMapInterface="BasicGeographicMap", list_="BasicArrayList", playerInputId="int")
    def __init__(self, geographicMapInterface, list_, playerInputId):
        ScrollMapPlayerGameInput._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(ScrollMapPlayerGameInput, self).__init__(list_, BasicArrayListD(), playerInputId)
        ScrollMapPlayerGameInput._init_fields(self)
        self.initInputProcessors()
        self.geographicMapInterface = geographicMapInterface
        self.inputList = list_
        self.init()
    

    # throws Exception
    @java_hints(dx="int", dy="int")
    def move(self, dx, dy):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.layer.event.ScrollMapEventHandler import ScrollMapEventHandler
        terrainTiledLayer = self.geographicMapInterface.getAllBinaryTiledLayer()
        terrainTiledLayer.moveDXY((_jw if [_jw for _jw in (-dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (-dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.scrollMapEvent.setDxDy((_jw if [_jw for _jw in (-dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (-dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        ScrollMapEventHandler.getInstance().fireEvent(self.scrollMapEvent)
    

    def init(self):
        self.maxBottom = self.getSpecialHeight()
        self.maxRight = self.getSpecialWidth()
    

    # throws Exception
    def scrollMiddleX(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        terrainTiledLayer = self.geographicMapInterface.getAllBinaryTiledLayer()
        displayInfo = DisplayInfoSingleton.getInstance()
        self.move(-terrainTiledLayer.getXP(), 0)
        if terrainTiledLayer.getWidth() < displayInfo.getLastWidth():
            diffX = ((displayInfo.getLastWidth() - terrainTiledLayer.getWidth()) >> 1)
            self.move((_jw if [_jw for _jw in (-diffX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0)
        else:
            diffX = ((terrainTiledLayer.getWidth() - displayInfo.getLastWidth()) >> 1)
            self.move(diffX, 0)
    

    # throws Exception
    @java_hints(anchor="int")
    def scrollY(self, anchor):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        terrainTiledLayer = self.geographicMapInterface.getAllBinaryTiledLayer()
        displayInfo = DisplayInfoSingleton.getInstance()
        if anchor == Graphics.TOP:
            self.logUtil.putF("Top", self, "scrollY")
        elif anchor == Graphics.BOTTOM:
            self.logUtil.putF("Bottom", self, "scrollY")
            diffY = (terrainTiledLayer.getHeight() - displayInfo.getLastHeight())
            self.move(0, diffY)
        elif anchor == Graphics.VCENTER:
            self.logUtil.putF("Center", self, "scrollY")
            diffY = java_divide((terrainTiledLayer.getHeight() - displayInfo.getLastHeight()), 2)
            self.move(0, diffY)
        else:
            raise Exception("No Such Anchor Supported")
    

    # throws Exception
    def up(self):
        y = self.geographicMapInterface.getAllBinaryTiledLayer().getYP() - 10
        if self.keepOnMapMinY(y):
            self.move(0, -10)
    

    # throws Exception
    def down(self):
        y = -self.geographicMapInterface.getAllBinaryTiledLayer().getYP() + 10
        if self.keepOnMapMaxY(y):
            self.move(0, 10)
    

    # throws Exception
    def right(self):
        x = self.geographicMapInterface.getAllBinaryTiledLayer().getYP() + 10
        if self.keepOnMapMinX(x):
            self.move(10, 0)
    

    # throws Exception
    def left(self):
        x = -self.geographicMapInterface.getAllBinaryTiledLayer().getYP() - 10
        if self.keepOnMapMaxX(x):
            self.move(-10, 0)
    

    def initInputProcessors(self):
        from ab.org.allbinary.game.input.ScrollMapUpGameInputProcessor import ScrollMapUpGameInputProcessor
        from ab.org.allbinary.game.input.ScrollMapDownGameInputProcessor import ScrollMapDownGameInputProcessor
        from ab.org.allbinary.game.input.ScrollMapRightGameInputProcessor import ScrollMapRightGameInputProcessor
        from ab.org.allbinary.game.input.ScrollMapLeftGameInputProcessor import ScrollMapLeftGameInputProcessor
        from ab.org.allbinary.game.input.GameInputProcessorUtil import GameInputProcessorUtil
        from ab.javax.microedition.lcdui.Canvas import Canvas
        self.inputProcessorArray.__setitem__(Canvas.UP, ScrollMapUpGameInputProcessor(self))
        self.inputProcessorArray.__setitem__(Canvas.DOWN, ScrollMapDownGameInputProcessor(self))
        self.inputProcessorArray.__setitem__(Canvas.KEY_NUM9, ScrollMapRightGameInputProcessor(self))
        self.inputProcessorArray.__setitem__(Canvas.KEY_NUM7, ScrollMapLeftGameInputProcessor(self))
        GameInputProcessorUtil.init(self.inputProcessorArray)
    

    # throws Exception
    @java_hints(key="int")
    def processInputKey(self, key):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        self.inputProcessorArray[key].processEvent(AllBinaryGameLayerManager.getNullInstance(), GameKeyEvent.NONE)
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processInput(self, layerManager):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        try:
            size = self.inputList.size()
            key = 0
            for index in range(0, size):
                gameKeyEvent = self.inputList.get(index)
                key = gameKeyEvent.getKey()
                self.processInputKey(key)
            if self.isSingleKeyProcessing:
                self.clear()
            else:
                self.update()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.PROCESS_INPUT, e)
    

    def getSpecialHeight(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        terrainTiledLayer = self.geographicMapInterface.getAllBinaryTiledLayer()
        displayInfo = DisplayInfoSingleton.getInstance()
        if terrainTiledLayer.getHeight() > displayInfo.getLastHeight():
            return terrainTiledLayer.getHeight() - displayInfo.getLastHeight()
        else:
            return displayInfo.getLastHeight() - terrainTiledLayer.getHeight() + terrainTiledLayer.getCellHeight()
    

    def getSpecialWidth(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        terrainTiledLayer = self.geographicMapInterface.getAllBinaryTiledLayer()
        displayInfo = DisplayInfoSingleton.getInstance()
        if terrainTiledLayer.getWidth() > displayInfo.getLastWidth():
            return terrainTiledLayer.getWidth() - displayInfo.getLastWidth()
        else:
            return displayInfo.getLastWidth() - terrainTiledLayer.getWidth() + terrainTiledLayer.getCellWidth()
    

    @java_hints(newY="int")
    def keepOnMapMaxY(self, newY):
        y = self.geographicMapInterface.getAllBinaryTiledLayer().getYP()
        if y > (_jw if [_jw for _jw in (self.maxBottom + self.border,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return False
        else:
            return True
    

    @java_hints(newY="int")
    def keepOnMapMinY(self, newY):
        y = self.geographicMapInterface.getAllBinaryTiledLayer().getYP()
        if y < (_jw if [_jw for _jw in (-self.border,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return False
        else:
            return True
    

    @java_hints(newX="int")
    def keepOnMapMaxX(self, newX):
        x = self.geographicMapInterface.getAllBinaryTiledLayer().getXP()
        if x < (_jw if [_jw for _jw in ((_jw if [_jw for _jw in (-self.maxRight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) - self.border,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return False
        else:
            return True
    

    @java_hints(newX="int")
    def keepOnMapMinX(self, newX):
        x = self.geographicMapInterface.getAllBinaryTiledLayer().getXP()
        if x > self.border:
            return False
        else:
            return True
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.layer.event.ScrollMapEvent import ScrollMapEvent
# from org.allbinary.layer.event.ScrollMapEventHandler import ScrollMapEventHandler
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.game.input.InputFactory import InputFactory


