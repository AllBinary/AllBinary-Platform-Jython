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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput


@java_inherited_overloads
class WaypointRTSFormInput(RTSFormInput):
    def _java_defaults(self):
        vars(self).setdefault("WAYPOINT_EVENT", None)
        vars(self).setdefault("dragToSpotGameNotificationEvent", None)
        vars(self).setdefault("spotTakenGameNotificationEvent", None)
        vars(self).setdefault("buildingCollisionGameNotificationEvent", None)
        vars(self).setdefault("roadCollisionGameNotificationEvent", None)
        vars(self).setdefault("newWaypointGameNotificationEvent", None)
        vars(self).setdefault("noMoneyGameNotificationEvent", None)
        vars(self).setdefault("isPrimaryWaypointCreator", False)
        vars(self).setdefault("stickyAssociatedRtsLayer", None)

    def _init_fields(self):
        from ab.org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        from ab.org.allbinary.game.layer.NullRTSLayer import NullRTSLayer
        self.WAYPOINT_EVENT = RTSLayerEvent(NullRTSLayer.NULL_RTS_LAYER)
        if "dragToSpotGameNotificationEvent" not in vars(self): self.dragToSpotGameNotificationEvent = None
        if "spotTakenGameNotificationEvent" not in vars(self): self.spotTakenGameNotificationEvent = None
        if "buildingCollisionGameNotificationEvent" not in vars(self): self.buildingCollisionGameNotificationEvent = None
        if "roadCollisionGameNotificationEvent" not in vars(self): self.roadCollisionGameNotificationEvent = None
        if "newWaypointGameNotificationEvent" not in vars(self): self.newWaypointGameNotificationEvent = None
        if "noMoneyGameNotificationEvent" not in vars(self): self.noMoneyGameNotificationEvent = None
        if "isPrimaryWaypointCreator" not in vars(self): self.isPrimaryWaypointCreator = False
        self.stickyAssociatedRtsLayer = NullPathFindingLayer.NULL_PATH_FINDING_LAYER
    

    @java_hints(groupInterface="list[Group]", isPrimaryWaypointCreator="bool")
    def __init__(self, groupInterface, isPrimaryWaypointCreator):
        WaypointRTSFormInput._java_defaults(self)
        from ab.org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        super(WaypointRTSFormInput, self).__init__(groupInterface)
        WaypointRTSFormInput._init_fields(self)
        self.isPrimaryWaypointCreator = isPrimaryWaypointCreator
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        basicColorFactory = BasicColorFactory.getInstance()
        self.dragToSpotGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().DRAG_TO_SPOT, smallIntegerSingletonFactory.getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
        self.spotTakenGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().SPOT_TAKEN, smallIntegerSingletonFactory.getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
        self.buildingCollisionGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().BUILDING_COLLISION, smallIntegerSingletonFactory.getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
        self.roadCollisionGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().ROAD_COLLISION, smallIntegerSingletonFactory.getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
        self.newWaypointGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().NEW_WAYPOINT, smallIntegerSingletonFactory.getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
        self.noMoneyGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().NO_MONEY, smallIntegerSingletonFactory.getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(WaypointRTSFormInput, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        geographicMapCompositeInterface = allBinaryGameLayerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        self.dragToSpotGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.spotTakenGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.buildingCollisionGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.roadCollisionGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.newWaypointGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.noMoneyGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", point="GPoint")
    def processAtPoint(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, point):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(WaypointRTSFormInput, self), "process", layerManager)
        if java_predicate(self, "isStickyItemSelected") or associatedRtsLayer is CollidableDestroyableDamageableLayer.getNullInstance():
            if java_predicate(self, "isStickyItemSelected") and associatedRtsLayer is CollidableDestroyableDamageableLayer.getNullInstance():
                geographicMapCompositeInterface = layerManager
                geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
                allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
                x = point.getX() + allBinaryTiledLayer.getXP()
                y = point.getY() + allBinaryTiledLayer.getYP()
                geographicMapCellPosition = geographicMapInterface.getCellPositionAtXY(x, y)
                self.processCellPosition(rtsPlayerLayerInterface, layerManager, geographicMapCellPosition)
            else:
                if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                    GameNotificationEventHandler.getInstance().fireEvent(self.dragToSpotGameNotificationEvent)
        else:
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.spotTakenGameNotificationEvent)
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", geographicMapCellPosition="GeographicMapCellPosition")
    def processCellPosition(self, rtsPlayerLayerInterface, layerManager, geographicMapCellPosition):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        itemIndex = self.getSelectedStickyItemIndex()
        if self.newUnconstructedRTSLayerInterfaceArray[itemIndex] is CollidableDestroyableDamageableLayer.getNullInstance():
            self.newUnconstructedRTSLayerInterfaceArray.__setitem__(itemIndex, self.getInstance(layerManager, self.getSelectedStickyItem(), geographicMapCellPosition))
        else:
            cellPoint = geographicMapCellPosition.getPoint()
            rtsLayer = self.newUnconstructedRTSLayerInterfaceArray[itemIndex]
            rtsLayer.setPosition(cellPoint.getX(), cellPoint.getY(), rtsLayer.getZP())
            geographicMapCompositeInterface = rtsLayer.allBinaryGameLayerManagerP
            geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
            rtsLayer.geographicMapCellPositionAreaBase.update(geographicMapInterface)
        self.attemptBuild(rtsPlayerLayerInterface, layerManager, self.newUnconstructedRTSLayerInterfaceArray[itemIndex], itemIndex)
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", item="ABCustomItem", index="int")
    def processStickyGameSpecific(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.layer.Layer import Layer
        self.logUtil.putF("Set Sticking Item: " + java_str(item), self, "processSticky")
        self.setSelectedStickyItem(item)
        self.setSelectedStickyItemIndex(index)
        self.setStickyItemSelected(True)
        self.stickyAssociatedRtsLayer = associatedRtsLayer
        self.getHashtable().put(Layer.ID, associatedRtsLayer)
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", layerInterface="RTSLayer", itemIndex="int")
    def attemptBuild(self, rtsPlayerLayerInterface, layerManager, layerInterface, itemIndex):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.game.input.RTSPlayerGameInput import RTSPlayerGameInput
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.capital.Capital import Capital
        from ab.org.allbinary.game.layer.waypoint.WaypointCellPositionHistory import WaypointCellPositionHistory
        from ab.org.allbinary.game.layer.waypoint.WaypointLayer import WaypointLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
        self.logUtil.putF("Layer: " + java_str(layerInterface), self, "attemptBuild")
        if layerInterface is None:
            self.logUtil.put("Layer was null", self, "attemptBuild", Exception())
            return False
        geographicMapCellPositionArea = layerInterface.geographicMapCellPositionAreaBase
        list_ = geographicMapCellPositionArea.getOccupyingGeographicMapCellPositionList()
        if DropCellPositionHistory.getInstance().anyCellPositionWithDrop(list_) or WaypointCellPositionHistory.getInstance().anyCellPositionWithDrop(list_):
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.buildingCollisionGameNotificationEvent)
            return False
        geographicMapCompositeInterface = layerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        raceTrackGeographicMapCellTypeFactory = geographicMapInterface.getGeographicMapCellTypeFactory()
        geographicMapCellType = None
        index = list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            geographicMapCellType = geographicMapInterface.getCellTypeAt(list_.get(index))
            if raceTrackGeographicMapCellTypeFactory.isPath(geographicMapCellType):
                rtsPlayerLayerInterface.add(ErrorSound.getInstance())
                if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                    GameNotificationEventHandler.getInstance().fireEvent(self.roadCollisionGameNotificationEvent)
                return False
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
            capital.removeMoney(cost)
            WaypointCellPositionHistory.getInstance().addList(list_, layerInterface)
            geographicMapCellPosition = geographicMapInterface.getCellPositionAtXY(layerInterface.getXP(), layerInterface.getYP())
            waypointLayer = layerInterface
            self.addWayPoint(waypointLayer)
            rtsPlayerGameInput = rtsPlayerLayerInterface.getPlayerGameInput()
            rtsPlayerGameInput.setSelectedRTSLayer(layerInterface, geographicMapCellPosition)
            advancedRTSPlayerLayerInterface = rtsPlayerLayerInterface
            advancedRTSPlayerLayerInterface.getAdvancedPlayerOwnedRTSLayers().addWaypoint(layerInterface)
            layerManager.append(layerInterface)
            waypointAvancedRTSGameLayer = waypointLayer
            rtsPlayerLayerInterface.add(waypointAvancedRTSGameLayer.getWaypointBehavior().getWaypoint().getSound())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.newWaypointGameNotificationEvent)
            return True
        else:
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.noMoneyGameNotificationEvent)
            return False
    

    # throws Exception
    @java_hints(layerInterface="WaypointLayer")
    def addWayPoint(self, layerInterface):
        from ab.org.allbinary.game.input.form.PrimaryWaypointHelper import PrimaryWaypointHelper
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil
        from ab.org.allbinary.game.layer.waypoint.WaypointLayer import WaypointLayer
        from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandlerFactory import WaypointEventHandlerFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stickyAssociatedAdvandedRtsLayer = self.stickyAssociatedRtsLayer
        list_ = stickyAssociatedAdvandedRtsLayer.getWaypointBehavior().getOwnedWaypointList()
        RTSLayerUtil.getInstance().destroyAndClear(list_)
        list_.add(layerInterface)
        if self.isPrimaryWaypointCreator:
            PrimaryWaypointHelper.getInstance().setWaypointLayer(layerInterface)
        self.WAYPOINT_EVENT.setRtsLayer(layerInterface)
        WaypointEventHandlerFactory.getInstance(layerInterface.getGroupInterface()[0]).fireEvent(self.WAYPOINT_EVENT)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.game.input.RTSPlayerGameInput import RTSPlayerGameInput
# from org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
# from org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
# from org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
# from org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.layer.capital.Capital import Capital
# from org.allbinary.game.layer.waypoint.WaypointCellPositionHistory import WaypointCellPositionHistory
# from org.allbinary.game.layer.waypoint.WaypointLayer import WaypointLayer
# from org.allbinary.game.layer.waypoint.event.WaypointEventHandlerFactory import WaypointEventHandlerFactory
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
# from org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
# from org.allbinary.game.layer.NullRTSLayer import NullRTSLayer
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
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
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory


