# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput


@java_inherited_overloads
class RTSPlayerGameInput(PlayerGameInput):
    def _java_defaults(self):
        vars(self).setdefault("inputProcessorArray", None)
        vars(self).setdefault("removeInputProcessorArray", None)
        vars(self).setdefault("inputList", None)
        vars(self).setdefault("isSingleKeyProcessing", False)
        vars(self).setdefault("gameCanvas", None)
        vars(self).setdefault("motionGestureInputList", None)
        vars(self).setdefault("scrollPlayerGameInput", None)
        vars(self).setdefault("selectedRTSLayerPlayerGameInput", None)
        vars(self).setdefault("towerInfoPaintable", None)
        vars(self).setdefault("rtsPlayerLayerInterface", None)
        vars(self).setdefault("layerPositionFinderInterface", None)
        vars(self).setdefault("selectedRtsFormInput", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
        self.inputProcessorArray = [None] * (InputFactory.getInstance().MAX)
        self.removeInputProcessorArray = [None] * (InputFactory.getInstance().MAX)
        if "inputList" not in vars(self): self.inputList = None
        self.isSingleKeyProcessing = Features.getInstance().isFeature(InputFeatureFactory.getInstance().SINGLE_KEY_REPEAT_PRESS) or Features.getInstance().isFeature(InputFeatureFactory.getInstance().SINGLE_KEY_PRESS)
        if "gameCanvas" not in vars(self): self.gameCanvas = None
        self.motionGestureInputList = BasicArrayListD()
        if "scrollPlayerGameInput" not in vars(self): self.scrollPlayerGameInput = None
        if "selectedRTSLayerPlayerGameInput" not in vars(self): self.selectedRTSLayerPlayerGameInput = None
        if "towerInfoPaintable" not in vars(self): self.towerInfoPaintable = None
        if "rtsPlayerLayerInterface" not in vars(self): self.rtsPlayerLayerInterface = None
        if "layerPositionFinderInterface" not in vars(self): self.layerPositionFinderInterface = None
        self.selectedRtsFormInput = NullRTSFormInputFactory.getInstance()
    

    @java_hints(gameCanvas="AllBinaryGameCanvas", inputList="BasicArrayList", playerInputId="int", towerInfoPaintable="RTSLayerInfoPaintable", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerPositionFinderInterface="LayerPositionFinderInterface", selectRTSLayerVisitorFactoryInterface="SelectRTSLayerVisitorFactoryInterface")
    def __init__(self, gameCanvas, inputList, playerInputId, towerInfoPaintable, rtsPlayerLayerInterface, layerPositionFinderInterface, selectRTSLayerVisitorFactoryInterface):
        RTSPlayerGameInput._java_defaults(self)
        from ab.org.allbinary.game.input.SelectedRTSLayersPlayerGameInput import SelectedRTSLayersPlayerGameInput
        from ab.org.allbinary.game.input.ScrollMapPlayerGameInput import ScrollMapPlayerGameInput
        from ab.org.allbinary.game.layer.RTSLayerInfoPaintable import RTSLayerInfoPaintable
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.game.layer.NullRTSLayer import NullRTSLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        super(RTSPlayerGameInput, self).__init__(inputList, BasicArrayListD(), playerInputId)
        RTSPlayerGameInput._init_fields(self)
        self.initInputProcessors()
        self.gameCanvas = gameCanvas
        self.inputList = inputList
        self.towerInfoPaintable = towerInfoPaintable
        self.rtsPlayerLayerInterface = rtsPlayerLayerInterface
        self.selectedRTSLayerPlayerGameInput = SelectedRTSLayersPlayerGameInput(self.getRTSLayerInfoPaintable(), self.getRtsPlayerLayerInterface(), self.inputList, playerInputId, selectRTSLayerVisitorFactoryInterface)
        if self.rtsPlayerLayerInterface is not NullRTSLayer.NULL_RTS_LAYER:
            self.setSelectedRtsFormInput(self.rtsPlayerLayerInterface.getRTSFormInput())
        geographicMapCompositeInterface = self.gameCanvas.getLayerManager()
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        self.scrollPlayerGameInput = ScrollMapPlayerGameInput(geographicMapInterface, self.inputList, playerInputId)
        self.layerPositionFinderInterface = layerPositionFinderInterface
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        self.selectedRTSLayerPlayerGameInput.setAllBinaryGameLayerManager(allBinaryGameLayerManager)
        if self.selectedRtsFormInput is not NullRTSFormInputFactory.getInstance():
            self.selectedRtsFormInput.setAllBinaryGameLayerManager(allBinaryGameLayerManager)
    

    @java_hints(displayChangeEvent="DisplayChangeEvent")
    def onDisplayChangeEvent(self, displayChangeEvent):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        try:
            self.logUtil.putF(self.commonStrings.START, self, "onDisplayChangeEvent")
            self.getRTSLayerInfoPaintable().update()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onDisplayChangeEvent", e)
    

    # throws Exception
    def left(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        self.rtsPlayerLayerInterface.getCurrentScrollSelectionForm().processInputKey(Canvas.LEFT)
    

    # throws Exception
    def right(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        self.rtsPlayerLayerInterface.getCurrentScrollSelectionForm().processInputKey(Canvas.RIGHT)
    

    def initInputProcessors(self):
        from ab.org.allbinary.game.input.RTSPlayerLeftGameInputProcessor import RTSPlayerLeftGameInputProcessor
        from ab.org.allbinary.game.input.RTSPlayerRightGameInputProcessor import RTSPlayerRightGameInputProcessor
        from ab.org.allbinary.game.input.RTSPlayerFireGameInputProcessor import RTSPlayerFireGameInputProcessor
        from ab.org.allbinary.game.input.GameInputProcessorUtil import GameInputProcessorUtil
        from ab.org.allbinary.game.input.GameInputProcessorUtil import GameInputProcessorUtil
        from ab.javax.microedition.lcdui.Canvas import Canvas
        self.inputProcessorArray.__setitem__(Canvas.LEFT, RTSPlayerLeftGameInputProcessor(self))
        self.inputProcessorArray[Canvas.KEY_NUM0] = self.inputProcessorArray[Canvas.LEFT]
        self.inputProcessorArray.__setitem__(Canvas.RIGHT, RTSPlayerRightGameInputProcessor(self))
        self.inputProcessorArray[Canvas.KEY_POUND] = self.inputProcessorArray[Canvas.RIGHT]
        self.removeInputProcessorArray.__setitem__(Canvas.KEY_NUM1, RTSPlayerFireGameInputProcessor(self))
        self.removeInputProcessorArray[Canvas.KEY_NUM3] = self.removeInputProcessorArray[Canvas.KEY_NUM1]
        self.removeInputProcessorArray[Canvas.KEY_NUM3] = self.removeInputProcessorArray[Canvas.KEY_NUM1]
        self.removeInputProcessorArray[Canvas.LEFT] = self.removeInputProcessorArray[Canvas.KEY_NUM1]
        self.removeInputProcessorArray[Canvas.RIGHT] = self.removeInputProcessorArray[Canvas.KEY_NUM1]
        self.removeInputProcessorArray[Canvas.KEY_NUM0] = self.removeInputProcessorArray[Canvas.KEY_NUM1]
        self.removeInputProcessorArray[Canvas.KEY_POUND] = self.removeInputProcessorArray[Canvas.KEY_NUM1]
        GameInputProcessorUtil.init(self.inputProcessorArray)
        GameInputProcessorUtil.init(self.removeInputProcessorArray)
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processInput(self, layerManager):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        try:
            self.processMotionInput(layerManager)
            size = self.inputList.size()
            key = 0
            for index in range(0, size):
                gameKeyEvent = self.inputList.get(index)
                key = gameKeyEvent.getKey()
                self.getScrollPlayerGameInput().processInputKey(key)
                self.getSelectedBuildingPlayerGameInput().processInputKey(key)
                self.inputProcessorArray[key].processEvent(layerManager, gameKeyEvent)
                self.removeInputProcessorArray[key].processEvent(layerManager, gameKeyEvent)
            if java_predicate(self, "isIsSingleKeyProcessing"):
                self.clear()
            else:
                self.update()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.PROCESS_INPUT, e)
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processMotionInput(self, layerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(motionGestureEvent="MotionGestureEvent")
    def select(self, motionGestureEvent):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        point = motionGestureEvent.getCurrentPoint()
        geographicMapCompositeInterface = self.gameCanvas.getLayerManager()
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        x = point.getX() + allBinaryTiledLayer.getXP()
        y = point.getY() + allBinaryTiledLayer.getYP()
        geographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(x, y)
        if geographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            SecondaryPlayerQueueFactory.getInstance().add(SelectSound.getInstance())
            layer = self.layerPositionFinderInterface.getLayerInterface(geographicMapCellPosition)
            if layer is AllBinaryLayer.NULL_ALLBINARY_LAYER:
                layer = CollidableDestroyableDamageableLayer.getNullInstance()
            else:
                geographicMapCellPosition = geographicMapInterface.getCellPositionAtXY(layer.getXP(), layer.getYP())
            foundRTSLayer = layer
            self.setSelectedRTSLayer(foundRTSLayer, geographicMapCellPosition)
        else:
            commonLabels = CommonLabels.getInstance()
            self.logUtil.putF(unicode(StringMaker().append("Off Of Map -").append(commonLabels.WIDTH_LABEL).appendint(int(allBinaryTiledLayer.getWidth())).append(commonLabels.HEIGHT_LABEL).appendint(int(allBinaryTiledLayer.getHeight()))), self, "select")
    

    # throws Exception
    @java_hints(rtsLayer="CollidableDestroyableDamageableLayer", geographicMapCellPosition="GeographicMapCellPosition")
    def setSelectedRTSLayer(self, rtsLayer, geographicMapCellPosition):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.getSelectedBuildingPlayerGameInput().setSelectedRTSLayer(rtsLayer)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        geographicMapCellPosition = self.getSelectedRtsFormInput().getSelectedGeographicCellPosition()
        geographicMapCompositeInterface = self.gameCanvas.getLayerManager()
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        graphics.setColor(int(BasicColorFactory.getInstance().GREEN))
        list_ = self.getSelectedBuildingPlayerGameInput().getPaintSelectedRTSLayersList()
        width = 0
        height = 0
        if list_.size() > 0:
            for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                rtsLayer = list_.get(index)
                width = rtsLayer.getWidth()
                height = rtsLayer.getHeight()
                graphics.drawRect(rtsLayer.getXP() - allBinaryTiledLayer.getXP(), rtsLayer.getYP() - allBinaryTiledLayer.getYP(), width, height)
        elif geographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            point = geographicMapCellPosition.getPoint()
            width = allBinaryTiledLayer.getCellWidth()
            height = allBinaryTiledLayer.getCellHeight()
            graphics.drawRect(point.getX() - allBinaryTiledLayer.getXP(), point.getY() - allBinaryTiledLayer.getYP(), width, height)
    

    def updatePaintable(self):
        pass
    

    def getSelectedBuildingPlayerGameInput(self):
        return self.selectedRTSLayerPlayerGameInput
    

    def getSelectedRtsFormInput(self):
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        return self.selectedRtsFormInput
    

    @java_hints(selectedRtsFormInput="RTSFormInput")
    def setSelectedRtsFormInput(self, selectedRtsFormInput):
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(unicode(StringMaker().append("RTSFormInput: ").append(StringUtil.getInstance().toString(selectedRtsFormInput))), self, "setSelectedRtsFormInput")
        self.selectedRtsFormInput = selectedRtsFormInput
    

    def getRtsPlayerLayerInterface(self):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        return self.rtsPlayerLayerInterface
    

    def getRTSLayerInfoPaintable(self):
        from ab.org.allbinary.game.layer.RTSLayerInfoPaintable import RTSLayerInfoPaintable
        return self.towerInfoPaintable
    

    def getMotionGestureInputList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.motionGestureInputList
    

    def getGameCanvas(self):
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        return self.gameCanvas
    

    def isIsSingleKeyProcessing(self):
        return self.isSingleKeyProcessing
    

    def getScrollPlayerGameInput(self):
        return self.scrollPlayerGameInput
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.input.form.RTSFormInput import RTSFormInput
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.RTSLayerInfoPaintable import RTSLayerInfoPaintable
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.layer.NullRTSLayer import NullRTSLayer
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
# from org.allbinary.media.audio.SelectSound import SelectSound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.string.CommonLabels import CommonLabels
from ab.org.allbinary.game.input.InputFactory import InputFactory


