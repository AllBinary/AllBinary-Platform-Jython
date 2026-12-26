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
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.game.input.form.BuildingRTSFormInput import BuildingRTSFormInput


@java_inherited_overloads
class BuildingAdvancedRTSFormInput(BuildingRTSFormInput):
    def _java_defaults(self):
        vars(self).setdefault("atLeastOneHouseGameNotificationEvent", None)
        vars(self).setdefault("BUILD_BUILDING_RTS_LAYER_EVENT", None)

    def _init_fields(self):
        from ab.org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        if "atLeastOneHouseGameNotificationEvent" not in vars(self): self.atLeastOneHouseGameNotificationEvent = None
        self.BUILD_BUILDING_RTS_LAYER_EVENT = RTSLayerEvent(NullPathFindingLayer.NULL_PATH_FINDING_LAYER)
    

    @java_hints(groupInterface="list[Group]", isUnitProducer="bool")
    def __init__(self, groupInterface, isUnitProducer):
        BuildingAdvancedRTSFormInput._java_defaults(self)
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        super(BuildingAdvancedRTSFormInput, self).__init__(groupInterface, isUnitProducer)
        BuildingAdvancedRTSFormInput._init_fields(self)
        basicColorFactory = BasicColorFactory.getInstance()
        self.atLeastOneHouseGameNotificationEvent = GameNotificationEvent(self, "Build At Least One House First", SmallIntegerSingletonFactory.getInstance().getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(BuildingAdvancedRTSFormInput, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        geographicMapCompositeInterface = allBinaryGameLayerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        self.atLeastOneHouseGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
    

    def isPositionBlocked(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointCellPositionHistory import WaypointCellPositionHistory
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
        if DropCellPositionHistory.getInstance().isCellPositionWithDrop(self.getSelectedGeographicCellPosition()) or WaypointCellPositionHistory.getInstance().isCellPositionWithDrop(self.getSelectedGeographicCellPosition()):
            return True
        else:
            return False
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerInterface="RTSLayer")
    def isBuildAttemptValid(self, rtsPlayerLayerInterface, layerInterface):
        from ab.org.allbinary.game.layer.AdvancedPlayerOwnedRTSLayers import AdvancedPlayerOwnedRTSLayers
        from ab.org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        advancedRTSPlayerLayerInterface = rtsPlayerLayerInterface
        advancedPlayerOwnedRTSLayers = advancedRTSPlayerLayerInterface.getAdvancedPlayerOwnedRTSLayers()
        totalHouses = advancedPlayerOwnedRTSLayers.getHouseList().size()
        if totalHouses < 1 and layerInterface.getName().find(" House") < 0:
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.atLeastOneHouseGameNotificationEvent)
            return False
        return java_super_call(super(BuildingAdvancedRTSFormInput, self), "isBuildAttemptValid", rtsPlayerLayerInterface, layerInterface)
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", layerInterface="RTSLayer")
    def add(self, rtsPlayerLayerInterface, layerManager, layerInterface):
        from ab.org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.building.event.BuildingEventHandler import BuildingEventHandler
        from ab.org.allbinary.game.layer.building.event.LocalPlayerBuildingEventHandler import LocalPlayerBuildingEventHandler
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.BUILD_BUILDING_RTS_LAYER_EVENT.setRtsLayer(layerInterface)
        BuildingEventHandler.getInstance().fireEvent(self.BUILD_BUILDING_RTS_LAYER_EVENT)
        if java_predicate((rtsPlayerLayerInterface), "isLocalPlayer"):
            LocalPlayerBuildingEventHandler.getInstance().fireEvent(self.BUILD_BUILDING_RTS_LAYER_EVENT)
        java_super_call(super(BuildingAdvancedRTSFormInput, self), "add", rtsPlayerLayerInterface, layerManager, layerInterface)
# from org.allbinary.game.layer.AdvancedPlayerOwnedRTSLayers import AdvancedPlayerOwnedRTSLayers
# from org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.layer.building.event.BuildingEventHandler import BuildingEventHandler
# from org.allbinary.game.layer.building.event.LocalPlayerBuildingEventHandler import LocalPlayerBuildingEventHandler
# from org.allbinary.game.layer.waypoint.WaypointCellPositionHistory import WaypointCellPositionHistory
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
# from org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
# from org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.media.audio.ErrorSound import ErrorSound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory


