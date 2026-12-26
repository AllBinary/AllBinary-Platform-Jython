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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.motion.gesture.observer.BaseMotionGestureEventListener import BaseMotionGestureEventListener
from ab.org.allbinary.game.input.RTSPlayerGameInput import RTSPlayerGameInput


@java_inherited_overloads
class HumanRTSPlayerGameInput(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RTSPlayerGameInput, BaseMotionGestureEventListener))
    def _java_defaults(self):
        vars(self).setdefault("isDragging", False)
        vars(self).setdefault("gameStateFactory", None)
        vars(self).setdefault("rectangleCollisionUtil", None)
        vars(self).setdefault("touchMotionGestureFactory", None)
        vars(self).setdefault("PRESSED", None)
        vars(self).setdefault("RELEASED", None)
        vars(self).setdefault("touchButtonsBuilderFactory", None)
        vars(self).setdefault("notYoursGameNotificationEvent", None)
        vars(self).setdefault("selectedRtsLayer", None)
        vars(self).setdefault("startPoint", None)
        vars(self).setdefault("endPoint", None)
        vars(self).setdefault("POSSIBLE", None)
        vars(self).setdefault("AT", None)
        vars(self).setdefault("METHOD", None)
        vars(self).setdefault("ADDING", None)
        vars(self).setdefault("SPACE", None)
        vars(self).setdefault("multiSelectPaintable", None)

    def _init_fields(self):
        from ab.org.allbinary.game.layer.MultiSelectPaintable import MultiSelectPaintable
        from ab.org.allbinary.game.state.GameStateFactory import GameStateFactory
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
        self.isDragging = False
        self.gameStateFactory = GameStateFactory.getInstance()
        self.rectangleCollisionUtil = RectangleCollisionUtil.getInstance()
        self.touchMotionGestureFactory = TouchMotionGestureFactory.getInstance()
        self.PRESSED = self.touchMotionGestureFactory.PRESSED
        self.RELEASED = self.touchMotionGestureFactory.RELEASED
        if "touchButtonsBuilderFactory" not in vars(self): self.touchButtonsBuilderFactory = None
        if "notYoursGameNotificationEvent" not in vars(self): self.notYoursGameNotificationEvent = None
        self.selectedRtsLayer = CollidableDestroyableDamageableLayer.getNullInstance()
        self.startPoint = PointFactory.getInstance().ZERO_ZERO
        self.endPoint = PointFactory.getInstance().ZERO_ZERO
        self.POSSIBLE = "Possible: "
        self.AT = "At: "
        self.METHOD = "makeSelection"
        self.ADDING = "Adding: "
        self.SPACE = CommonSeps.getInstance().SPACE
        self.multiSelectPaintable = MultiSelectPaintable()
    

    @java_hints(gameCanvas="AllBinaryGameCanvas", inputList="BasicArrayList", playerInputId="int", towerInfoPaintable="RTSLayerInfoPaintable", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerPositionFinderInterface="LayerPositionFinderInterface", selectRTSLayerVisitorFactoryInterface="SelectRTSLayerVisitorFactoryInterface", touchButtonsBuilderFactory="TouchButtonsBuilderFactory")
    def __init__(self, gameCanvas, inputList, playerInputId, towerInfoPaintable, rtsPlayerLayerInterface, layerPositionFinderInterface, selectRTSLayerVisitorFactoryInterface, touchButtonsBuilderFactory):
        HumanRTSPlayerGameInput._java_defaults(self)
        from ab.org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
        from ab.org.allbinary.game.layer.RTSLayerInfoPaintable import RTSLayerInfoPaintable
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.input.motion.button.TouchButtonsBuilderFactory import TouchButtonsBuilderFactory
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        super(HumanRTSPlayerGameInput, self).__init__(gameCanvas, inputList, playerInputId, towerInfoPaintable, rtsPlayerLayerInterface, layerPositionFinderInterface, selectRTSLayerVisitorFactoryInterface)
        HumanRTSPlayerGameInput._init_fields(self)
        self.touchButtonsBuilderFactory = touchButtonsBuilderFactory
        basicColorFactory = BasicColorFactory.getInstance()
        self.notYoursGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().NOT_YOURS, SmallIntegerSingletonFactory.getInstance().getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        BasicMotionGesturesHandler.getInstance().addListenerInterface(self)
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        geographicMapCompositeInterface = allBinaryGameLayerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        self.notYoursGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processDraggingMotionInput(self, layerManager):
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        motionGestureEvent = self.getMotionGestureInputList().get((_jw if [_jw for _jw in (self.getMotionGestureInputList().size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        motionGestureInput = motionGestureEvent.getMotionGesture()
        rtsFormInput = self.getSelectedRtsFormInput()
        if motionGestureInput is self.PRESSED:
            point = motionGestureEvent.getCurrentPoint()
            if self.getRtsPlayerLayerInterface().getCurrentScrollSelectionForm().isInForm(point):
                self.isDragging = rtsFormInput.processSticky(self.getSelectedRtsLayer(), self.getRtsPlayerLayerInterface(), layerManager, point)
        elif motionGestureInput is self.RELEASED:
            point = motionGestureEvent.getCurrentPoint()
            if self.getRtsPlayerLayerInterface().getCurrentScrollSelectionForm().isInForm(point):
                rtsFormInput.processAtPoint(self.getSelectedRtsLayer(), self.getRtsPlayerLayerInterface(), layerManager, point)
            elif java_predicate(rtsFormInput, "isStickyItemSelected"):
                previousRtsFormInput = rtsFormInput
                self.select(motionGestureEvent)
                self.getSelectedBuildingPlayerGameInput().selectAllPreselected()
                previousRtsFormInput.processAtPoint(self.getSelectedRtsLayer(), self.getRtsPlayerLayerInterface(), layerManager, point)
                self.getSelectedBuildingPlayerGameInput().deselectAllPreselected()
            else:
                self.select(motionGestureEvent)
            rtsFormInput.setStickyItemSelected(False)
            rtsFormInput.setSelectedStickyItem(ABCustomItem.getNullInstance())
            rtsFormInput.setSelectedStickyItemIndex(-1)
            return True
        return False
    

    def makeSelection(self):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        rtsLayerList = self.getRtsPlayerLayerInterface().getPlayerOwnedRTSLayers().rtsLayerList
        rectX1 = self.startPoint.getX()
        rectY1 = self.startPoint.getY()
        rectX2 = self.endPoint.getX()
        rectY2 = self.endPoint.getY()
        if rectX1 > rectX2:
            rectX2 = rectX1
            rectX1 = self.endPoint.getX()
        if rectY1 > rectY2:
            rectY2 = rectY1
            rectY1 = self.endPoint.getY()
        stringBuffer = StringMaker()
        stringBuffer.append(self.AT)
        stringBuffer.appendint(rectX1)
        stringBuffer.append(self.SPACE)
        stringBuffer.appendint(rectY1)
        stringBuffer.append(self.SPACE)
        stringBuffer.appendint(rectX2)
        stringBuffer.append(self.SPACE)
        stringBuffer.appendint(rectY2)
        self.logUtil.putF(unicode(stringBuffer), self, self.METHOD)
        rtsLayer = None
        for index in range((_jw if [_jw for _jw in (rtsLayerList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            rtsLayer = rtsLayerList.get(index)
            stringBuffer.delete(0, stringBuffer.length())
            viewPosition = rtsLayer.getViewPosition()
            stringBuffer.append(self.POSSIBLE)
            stringBuffer.append(rtsLayer.getName())
            stringBuffer.append(self.SPACE)
            stringBuffer.append(self.AT)
            stringBuffer.appendint(int((viewPosition.getX() + rtsLayer.getHalfWidth())))
            stringBuffer.append(self.SPACE)
            stringBuffer.appendint(int((viewPosition.getY() + rtsLayer.getHalfHeight())))
            self.logUtil.putF(unicode(stringBuffer), self, self.METHOD)
            if self.rectangleCollisionUtil.isInside(rectX1, rectY1, rectX2, rectY2, viewPosition.getX() + rtsLayer.getHalfWidth(), viewPosition.getY() + rtsLayer.getHalfHeight()):
                self.logUtil.putF(unicode(StringMaker().append(self.ADDING).append(rtsLayer.getName())), self, self.METHOD)
                rtsLayer.select()
                self.getSelectedBuildingPlayerGameInput().addSelectedRTSLayer(rtsLayer)
        gameLayer = self.getSelectedBuildingPlayerGameInput().getLastSelectedRtsLayer()
        if gameLayer is not CollidableDestroyableDamageableLayer.getNullInstance():
            lastRTSLayer = gameLayer
            if lastRTSLayer.getScrollSelectionForm() is not ScrollSelectionForm.getNullScrollSelectionForm():
                self.updateForm(lastRTSLayer.getScrollSelectionForm(), lastRTSLayer.getRTSFormInput())
                self.setSelectedRtsLayer(lastRTSLayer)
        self.updatePaintable()
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processSelectionBoxMotionInput(self, layerManager):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        for index in range((_jw if [_jw for _jw in (self.getMotionGestureInputList().size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            motionGestureEvent = self.getMotionGestureInputList().get(index)
            motionGestureInput = motionGestureEvent.getMotionGesture()
            point = motionGestureEvent.getCurrentPoint()
            if motionGestureInput is self.touchMotionGestureFactory.PRESSED:
                self.startPoint = point
                self.endPoint = point
            elif motionGestureInput is self.touchMotionGestureFactory.RELEASED:
                self.endPoint = point
                self.makeSelection()
                self.startPoint = PointFactory.getInstance().ZERO_ZERO
                self.endPoint = PointFactory.getInstance().ZERO_ZERO
            else:
                self.endPoint = point
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processMotionInput(self, layerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if self.getMotionGestureInputList().size() > 0:
            endDrag = self.processDraggingMotionInput(layerManager)
            if not (self.isDragging):
                self.processSelectionBoxMotionInput(layerManager)
            if endDrag:
                self.isDragging = False
        self.getMotionGestureInputList().clear()
    

    @java_hints(selectedRtsFormInput="RTSFormInput")
    def setSelectedRtsFormInput(self, selectedRtsFormInput):
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        logUtil = LogUtil.getInstance()
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START).append(StringUtil.getInstance().toString(selectedRtsFormInput))), self, "setSelectedRtsFormInput")
        java_super_call(super(HumanRTSPlayerGameInput, self), "setSelectedRtsFormInput", selectedRtsFormInput)
        self.setSelectedRtsLayer(CollidableDestroyableDamageableLayer.getNullInstance())
    

    @java_hints(rtsLayer="RTSLayer")
    def updateFormForLayer(self, rtsLayer):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        scrollSelectionForm = rtsLayer.getScrollSelectionForm()
        if scrollSelectionForm is not ScrollSelectionForm.getNullScrollSelectionForm() and self.getRtsPlayerLayerInterface().getGroupInterface()[0] == rtsLayer.getGroupInterface()[0]:
            self.updateForm(scrollSelectionForm, rtsLayer.getRTSFormInput())
            self.getSelectedBuildingPlayerGameInput().setSelectedRTSLayer(CollidableDestroyableDamageableLayer.getNullInstance())
            self.setSelectedRtsLayer(rtsLayer)
        else:
            self.getRtsPlayerLayerInterface().setCurrentScrollSelectionForm(self.getRtsPlayerLayerInterface().getBuildingScrollSelectionForm())
            self.setSelectedRtsFormInput(self.getRtsPlayerLayerInterface().getRTSFormInput())
            self.getSelectedBuildingPlayerGameInput().setSelectedRTSLayer(CollidableDestroyableDamageableLayer.getNullInstance())
    

    @java_hints(scrollSelectionForm="ScrollSelectionForm", rtfFormInput="RTSFormInput")
    def updateForm(self, scrollSelectionForm, rtfFormInput):
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        self.getRtsPlayerLayerInterface().setCurrentScrollSelectionForm(scrollSelectionForm)
        self.setSelectedRtsFormInput(rtfFormInput)
    

    # throws Exception
    @java_hints(rtSLayer="CollidableDestroyableDamageableLayer", geographicMapCellPosition="GeographicMapCellPosition")
    def setSelectedRTSLayer(self, rtSLayer, geographicMapCellPosition):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.input.motion.button.EndLevelNoBuildingSelectedTouchButtonsBuilder import EndLevelNoBuildingSelectedTouchButtonsBuilder
        from ab.org.allbinary.input.motion.button.EndLevelTouchButtonsBuilder import EndLevelTouchButtonsBuilder
        from ab.org.allbinary.input.motion.button.NoBuildingSelectedTouchButtonsBuilder import NoBuildingSelectedTouchButtonsBuilder
        from ab.org.allbinary.input.motion.button.RTSTouchButtonsBuilder import RTSTouchButtonsBuilder
        from ab.org.allbinary.media.audio.SelectBuildingSound import SelectBuildingSound
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        if rtSLayer is not CollidableDestroyableDamageableLayer.getNullInstance() and self.getRtsPlayerLayerInterface().getGroupInterface()[0] != rtSLayer.getGroupInterface()[0]:
            self.getRtsPlayerLayerInterface().add(ErrorSound.getInstance())
            GameNotificationEventHandler.getInstance().fireEvent(self.notYoursGameNotificationEvent)
            return
        gameCanvas = self.getGameCanvas()
        if rtSLayer is not CollidableDestroyableDamageableLayer.getNullInstance():
            self.getRtsPlayerLayerInterface().add(SelectBuildingSound.getInstance())
            rtsLayer = rtSLayer
            rtsLayer.select()
            self.updateFormForLayer(rtsLayer)
            if gameCanvas.getGameState() is self.gameStateFactory.PLAYING_GAME_STATE:
                if java_predicate(rtsLayer, "isSelfUpgradeable"):
                    gameCanvas.updateCurrentTouchInputFactory(RTSTouchButtonsBuilder())
                else:
                    gameCanvas.updateCurrentTouchInputFactory(NoBuildingSelectedTouchButtonsBuilder())
            else:
                endLevelTouchButtonsBuilder = EndLevelTouchButtonsBuilder()
                if self.touchButtonsBuilderFactory is not None:
                    endLevelTouchButtonsBuilder.add(self.touchButtonsBuilderFactory.getInstance())
                gameCanvas.updateCurrentTouchInputFactory(endLevelTouchButtonsBuilder)
        else:
            self.logUtil.putF("Set Player Default Form", self, "setSelectedRTSLayer")
            self.getRtsPlayerLayerInterface().setCurrentScrollSelectionForm(self.getRtsPlayerLayerInterface().getBuildingScrollSelectionForm())
            self.setSelectedRtsFormInput(self.getRtsPlayerLayerInterface().getRTSFormInput())
            self.getSelectedBuildingPlayerGameInput().setSelectedRTSLayer(CollidableDestroyableDamageableLayer.getNullInstance())
            if gameCanvas.getGameState() is self.gameStateFactory.PLAYING_GAME_STATE:
                gameCanvas.updateCurrentTouchInputFactory(NoBuildingSelectedTouchButtonsBuilder())
            else:
                endLevelNoBuildingSelectedTouchButtonsBuilder = EndLevelNoBuildingSelectedTouchButtonsBuilder()
                if self.touchButtonsBuilderFactory is not None:
                    endLevelNoBuildingSelectedTouchButtonsBuilder.add(self.touchButtonsBuilderFactory.getInstance())
                gameCanvas.updateCurrentTouchInputFactory(endLevelNoBuildingSelectedTouchButtonsBuilder)
        self.getSelectedRtsFormInput().setSelectedGeographicCellPosition(geographicMapCellPosition)
        self.getSelectedBuildingPlayerGameInput().setSelectedRTSLayer(rtSLayer)
        self.updatePaintable()
    

    def updatePaintable(self):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.paint.NullInitUpdatePaintable import NullInitUpdatePaintable
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        list_ = self.getSelectedBuildingPlayerGameInput().getSelectedBasicArrayList()
        if list_.size() > 1:
            geographicMapCompositeInterface = self.getGameCanvas()
            geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
            self.multiSelectPaintable.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
            self.multiSelectPaintable.update(list_)
            self.getRTSLayerInfoPaintable().updateRTSLayerInfoSelection(self.multiSelectPaintable)
        elif list_.size() == 1:
            rtsLayer = list_.get(0)
            self.getRTSLayerInfoPaintable().updateRTSLayerInfoSelection(rtsLayer.createHudPaintable())
        else:
            self.getRTSLayerInfoPaintable().updateRTSLayerInfoInit(NullInitUpdatePaintable.getInstance())
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        java_super_call(super(HumanRTSPlayerGameInput, self), "paint", graphics)
        if self.startPoint is not PointFactory.getInstance().ZERO_ZERO and self.endPoint is not PointFactory.getInstance().ZERO_ZERO:
            graphics.setColor(int(BasicColorFactory.getInstance().RED))
            rectX1 = self.startPoint.getX()
            rectY1 = self.startPoint.getY()
            rectX2 = self.endPoint.getX()
            rectY2 = self.endPoint.getY()
            if rectX1 > rectX2:
                rectX2 = rectX1
                rectX1 = self.endPoint.getX()
            if rectY1 > rectY2:
                rectY2 = rectY1
                rectY1 = self.endPoint.getY()
            graphics.drawRect(rectX1, rectY1, (_jw if [_jw for _jw in (rectX2 - rectX1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (rectY2 - rectY1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(motionGestureEvent="MotionGestureEvent")
    def onMotionGestureEvent(self, motionGestureEvent):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        self.getMotionGestureInputList().add(motionGestureEvent)
    

    @java_hints(motionGestureEvent="MotionGestureEvent")
    def onScrolledMotionGestureEvent(self, motionGestureEvent):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        pass
    

    def getSelectedRtsLayer(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        return self.selectedRtsLayer
    

    @java_hints(selectedRtsLayer="CollidableDestroyableDamageableLayer")
    def setSelectedRtsLayer(self, selectedRtsLayer):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.selectedRtsLayer = selectedRtsLayer
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.input.form.RTSFormInput import RTSFormInput
# from org.allbinary.game.layer.MultiSelectPaintable import MultiSelectPaintable
# from org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.RTSLayerInfoPaintable import RTSLayerInfoPaintable
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.state.GameStateFactory import GameStateFactory
# from org.allbinary.input.motion.button.EndLevelNoBuildingSelectedTouchButtonsBuilder import EndLevelNoBuildingSelectedTouchButtonsBuilder
# from org.allbinary.input.motion.button.EndLevelTouchButtonsBuilder import EndLevelTouchButtonsBuilder
# from org.allbinary.input.motion.button.NoBuildingSelectedTouchButtonsBuilder import NoBuildingSelectedTouchButtonsBuilder
# from org.allbinary.input.motion.button.RTSTouchButtonsBuilder import RTSTouchButtonsBuilder
# from org.allbinary.media.audio.SelectBuildingSound import SelectBuildingSound
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
# from org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.graphics.paint.NullInitUpdatePaintable import NullInitUpdatePaintable
# from org.allbinary.input.motion.button.TouchButtonsBuilderFactory import TouchButtonsBuilderFactory
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
# from org.allbinary.media.audio.ErrorSound import ErrorSound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


