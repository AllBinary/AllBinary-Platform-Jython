# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.game.input.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput


@java_inherited_overloads
class UnitRTSFormInput(RTSFormInput):
    DECAL_ID = None
    def _java_defaults(self):
        vars(self).setdefault("noMoneyGameNotificationEvent", None)
        vars(self).setdefault("newUnitGameNotificationEvent", None)

    def _init_fields(self):
        if "noMoneyGameNotificationEvent" not in vars(self): self.noMoneyGameNotificationEvent = None
        if "newUnitGameNotificationEvent" not in vars(self): self.newUnitGameNotificationEvent = None
    

    @java_hints(groupInterface="list[Group]")
    def __init__(self, groupInterface):
        UnitRTSFormInput._java_defaults(self)
        from ab.org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
        from ab.org.allbinary.game.layer.waypoint.WorkWaypoint import WorkWaypoint
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        super(UnitRTSFormInput, self).__init__(groupInterface)
        UnitRTSFormInput._init_fields(self)
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        basicColorFactory = BasicColorFactory.getInstance()
        self.noMoneyGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().NO_MONEY, smallIntegerSingletonFactory.getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
        self.newUnitGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().NEW_UNIT, smallIntegerSingletonFactory.getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
        self.getHashtable().put(WorkWaypoint.ID, smallIntegerSingletonFactory.getAt(50))
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(UnitRTSFormInput, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        geographicMapCompositeInterface = allBinaryGameLayerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        self.noMoneyGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.newUnitGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", item="ABCustomItem", itemIndex="int")
    def processGameSpecific(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, itemIndex):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.layer.Layer import Layer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(UnitRTSFormInput, self), "process", layerManager)
        associatedRtsLayer2 = associatedRtsLayer
        geographicMapCellPositionArea = associatedRtsLayer2.geographicMapCellPositionAreaBase
        geographicMapCellPosition = geographicMapCellPositionArea.getNextSurroundingGeographicMapCellPosition()
        self.getHashtable().put(Layer.ID, associatedRtsLayer)
        self.getHashtable().put(UnitRTSFormInput.DECAL_ID, (rtsPlayerLayerInterface).getDecalBasicColor())
        if self.newUnconstructedRTSLayerInterfaceArray[itemIndex] is CollidableDestroyableDamageableLayer.getNullInstance():
            self.newUnconstructedRTSLayerInterfaceArray.__setitem__(itemIndex, self.getInstance(layerManager, item, geographicMapCellPosition))
        else:
            selectedCellPoint = geographicMapCellPosition.getPoint()
            positionedLayer = self.newUnconstructedRTSLayerInterfaceArray[itemIndex]
            positionedLayer.setPosition(selectedCellPoint.getX(), selectedCellPoint.getY(), positionedLayer.getZP())
            geographicMapCompositeInterface = positionedLayer.allBinaryGameLayerManagerP
            geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
            positionedLayer.geographicMapCellPositionAreaBase.update(geographicMapInterface)
        cellPoint = geographicMapCellPosition.getMidPoint()
        rtsLayer = self.newUnconstructedRTSLayerInterfaceArray[itemIndex]
        rtsLayer.setPosition(cellPoint.getX() - rtsLayer.getHalfWidth(), cellPoint.getY() - rtsLayer.getHalfHeight(), rtsLayer.getZP())
        self.attemptBuild(associatedRtsLayer2, rtsPlayerLayerInterface, layerManager, rtsLayer, itemIndex)
    

    # throws Exception
    @java_hints(associatedRtsLayer="RTSLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", layerInterface="RTSLayer", itemIndex="int")
    def attemptBuild(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, layerInterface, itemIndex):
        from ab.org.allbinary.game.input.form.AssignWaypointsUtil import AssignWaypointsUtil
        from ab.org.allbinary.game.input.form.PlayersSingletonFactory import PlayersSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.game.layer.AdvancedPlayerOwnedRTSLayers import AdvancedPlayerOwnedRTSLayers
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.capital.Capital import Capital
        from ab.org.allbinary.game.layer.unit.UnitLayer import UnitLayer
        from ab.org.allbinary.media.audio.BuildingSound import BuildingSound
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        cost = layerInterface.getCost()
        capital = rtsPlayerLayerInterface.getCapital()
        stringBuffer = StringMaker()
        stringBuffer.append("Trying to Build: ")
        stringBuffer.append(layerInterface.getName())
        stringBuffer.append(" for: $")
        stringBuffer.appendint(cost)
        stringBuffer.append(" with ")
        stringBuffer.appendint(int(capital.getTotalMoney()))
        self.logUtil.putF(unicode(stringBuffer), self, "attemptBuild")
        if cost <= capital.getTotalMoney():
            layerInterface.construct(rtsPlayerLayerInterface)
            self.newUnconstructedRTSLayerInterfaceArray.__setitem__(itemIndex, CollidableDestroyableDamageableLayer.getNullInstance())
            rtsPlayerLayerInterface.add(BuildingSound.getInstance())
            capital.removeMoney(cost)
            AssignWaypointsUtil.getInstance().set(layerInterface, associatedRtsLayer)
            layerManager.appendAt(layerInterface, PlayersSingletonFactory.total)
            advancedRTSPlayerLayerInterface = rtsPlayerLayerInterface
            advancedPlayerOwnedRTSLayers = advancedRTSPlayerLayerInterface.getAdvancedPlayerOwnedRTSLayers()
            advancedPlayerOwnedRTSLayers.addUnit(layerInterface)
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.newUnitGameNotificationEvent)
        else:
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.noMoneyGameNotificationEvent)
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.game.layer.AdvancedPlayerOwnedRTSLayers import AdvancedPlayerOwnedRTSLayers
# from org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
# from org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
# from org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.layer.capital.Capital import Capital
# from org.allbinary.game.layer.unit.UnitLayer import UnitLayer
# from org.allbinary.game.layer.waypoint.WorkWaypoint import WorkWaypoint
# from org.allbinary.media.audio.BuildingSound import BuildingSound
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
# from org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
# from org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.media.audio.ErrorSound import ErrorSound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface


def _UnitRTSFormInput_DECAL_ID():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(23)

lazy_static(UnitRTSFormInput, "DECAL_ID", _UnitRTSFormInput_DECAL_ID)

