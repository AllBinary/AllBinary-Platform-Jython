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
# package org.allbinary.game.layer.unit

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
from ab.org.allbinary.game.layer.waypoint.event.WaypointEventListenerInterface import WaypointEventListenerInterface


@java_inherited_overloads
class UnitWaypointBehavior(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(WaypointBehaviorBase, WaypointEventListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("unitWaypointStrings", None)
        vars(self).setdefault("longWeaponRange", 0)
        vars(self).setdefault("sensorAction", None)
        vars(self).setdefault("completeTimeDelayHelper", None)
        vars(self).setdefault("currentGeographicMapCellHistoryP", None)
        vars(self).setdefault("lastPathGeographicMapCellPosition", None)
        vars(self).setdefault("currentPathGeographicMapCellPosition", None)
        vars(self).setdefault("FAKE_WAYPOINT_LAYER", None)
        vars(self).setdefault("targetList", None)
        vars(self).setdefault("possibleTargetList", None)
        vars(self).setdefault("associatedAdvancedRTSGameLayer", None)
        vars(self).setdefault("moving", False)
        vars(self).setdefault("movingFromStopped", False)
        vars(self).setdefault("waypointPathsListP", None)
        vars(self).setdefault("currentTargetDistance", 0)
        vars(self).setdefault("currentTargetLayerInterfaceP", None)
        vars(self).setdefault("trackingWaypoint", False)
        vars(self).setdefault("repeatedToLong", None)

    def _init_fields(self):
        from ab.org.allbinary.game.layer.SensorActionFactory import SensorActionFactory
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.commonSeps = CommonSeps.getInstance()
        self.unitWaypointStrings = UnitWaypointStrings.getInstance()
        self.longWeaponRange = 0
        self.sensorAction = SensorActionFactory.getInstance().ATTACK
        if "completeTimeDelayHelper" not in vars(self): self.completeTimeDelayHelper = None
        if "currentGeographicMapCellHistoryP" not in vars(self): self.currentGeographicMapCellHistoryP = None
        self.lastPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.currentPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        if "FAKE_WAYPOINT_LAYER" not in vars(self): self.FAKE_WAYPOINT_LAYER = None
        if "targetList" not in vars(self): self.targetList = None
        if "possibleTargetList" not in vars(self): self.possibleTargetList = None
        if "associatedAdvancedRTSGameLayer" not in vars(self): self.associatedAdvancedRTSGameLayer = None
        self.moving = False
        self.movingFromStopped = False
        self.waypointPathsListP = BasicArrayListUtil.getInstance().getImmutableInstance()
        self.currentTargetDistance = 2147483647
        self.currentTargetLayerInterfaceP = CollidableDestroyableDamageableLayer.getNullInstance()
        if "trackingWaypoint" not in vars(self): self.trackingWaypoint = False
        self.repeatedToLong = TimeDelayHelper(22000)
    

    @java_hints(associatedAdvancedRTSGameLayer="UnitLayer", fakeWaypoint="CollidableDestroyableDamageableLayer")
    def __init__(self, associatedAdvancedRTSGameLayer, fakeWaypoint):
        UnitWaypointBehavior._java_defaults(self)
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        super(UnitWaypointBehavior, self).__init__()
        UnitWaypointBehavior._init_fields(self)
        self.associatedAdvancedRTSGameLayer = associatedAdvancedRTSGameLayer
        self.completeTimeDelayHelper = TimeDelayHelper(30000)
        self.targetList = BasicArrayListD()
        self.possibleTargetList = BasicArrayListD()
        self.setWaypointPathsList(BasicArrayListUtil.getInstance().getImmutableInstance())
        self.currentGeographicMapCellHistoryP = GeographicMapCellHistory()
        self.FAKE_WAYPOINT_LAYER = fakeWaypoint
    

    @java_hints(weaponRange="int")
    def initRange(self, weaponRange):
        self.longWeaponRange = java_idiv(weaponRange, 2)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    @java_hints(event="RTSLayerEvent")
    def onWaypointEvent(self, event):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
        advancedRTSGameLayer = event.getRtsLayer()
        self.associatedAdvancedRTSGameLayer.waypointLogHelperP.onWaypointEvent(self.associatedAdvancedRTSGameLayer, advancedRTSGameLayer)
        if java_predicate(self.associatedAdvancedRTSGameLayer, "isSelected"):
            self.addWaypointFromUser(advancedRTSGameLayer)
        elif advancedRTSGameLayer.shouldAddWaypointFromBuilding():
            self.addWaypointFromBuilding(advancedRTSGameLayer)
    

    # throws Exception
    @java_hints(advancedRTSGameLayer="AdvancedRTSGameLayer")
    def addWaypointFromUser(self, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        pass
    

    # throws Exception
    @java_hints(advancedRTSGameLayer="AdvancedRTSGameLayer")
    def addWaypointFromBuilding(self, advancedRTSGameLayer):
        from ab.org.allbinary.game.input.form.PrimaryWaypointHelper import PrimaryWaypointHelper
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        if advancedRTSGameLayer is PrimaryWaypointHelper.getInstance().getWaypointLayer() or advancedRTSGameLayer.getParentLayer() is self.associatedAdvancedRTSGameLayer.getParentLayer():
            if not (self.targetList.contains(advancedRTSGameLayer)):
                self.associatedAdvancedRTSGameLayer.waypointLogHelperP.addWaypointFromBuilding(self.associatedAdvancedRTSGameLayer, advancedRTSGameLayer)
                if java_predicate(advancedRTSGameLayer, "isDestroyed"):
                    raise Exception("Trying to add a dead: " + java_str(advancedRTSGameLayer))
                self.targetList.add(advancedRTSGameLayer)
                self.associatedAdvancedRTSGameLayer.waypointLogHelperP.addWaypointFromBuildingList(self.associatedAdvancedRTSGameLayer, advancedRTSGameLayer, self.targetList)
    

    def isWaypointListEmptyOrOnlyTargets(self):
        return False
    

    # throws Exception
    @java_hints(index="int", rtsLayer="CollidableDestroyableDamageableLayer")
    def insertWaypoint(self, index, rtsLayer):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        if self.canInsertWaypoint(index, rtsLayer):
            self.associatedAdvancedRTSGameLayer.waypointLogHelperP.insertWaypoint(self.associatedAdvancedRTSGameLayer, index, rtsLayer, self.getName())
            if java_predicate(rtsLayer, "isDestroyed"):
                raise Exception("Trying to add a dead: " + java_str(rtsLayer))
            self.targetList.addAt(index, rtsLayer)
            self.associatedAdvancedRTSGameLayer.waypointLogHelperP.insertWaypointList(self.associatedAdvancedRTSGameLayer, index, rtsLayer, self.getName(), self.targetList)
            return True
        return False
    

    def move(self):
        if java_predicate(self, "isMoving"):
            self.setMovingFromStopped(False)
        else:
            self.setMovingFromStopped(True)
        self.setMoving(False)
    

    # throws Exception
    @java_hints(pathsList="BasicArrayList")
    def setRandomGeographicMapCellHistory(self, pathsList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        size = pathsList.size()
        self.associatedAdvancedRTSGameLayer.waypointLogHelperP.setRandomGeographicMapCellHistoryList(self.associatedAdvancedRTSGameLayer, pathsList)
        if size > 0:
            geographicMapCellPositionBasicArrayList = BasicArrayListUtil.getInstance().getRandom(pathsList)
            self.setGeographicMapCellHistoryPath(geographicMapCellPositionBasicArrayList)
    

    # throws Exception
    @java_hints(geographicMapCellPositionBasicArrayList="BasicArrayList")
    def setGeographicMapCellHistoryPath(self, geographicMapCellPositionBasicArrayList):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.lastPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        if self.associatedAdvancedRTSGameLayer.showMoreCaptionStates:
            self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.PATHING, BasicColorFactory.getInstance().GREEN)
        self.currentGeographicMapCellHistoryP.init()
        self.associatedAdvancedRTSGameLayer.init(self.currentGeographicMapCellHistoryP, geographicMapCellPositionBasicArrayList)
        self.setTrackingWaypoint(True)
        self.getCompleteTimeDelayHelper().setStartTimeTNT()
    

    @java_hints(index="int", rtsLayer="CollidableDestroyableDamageableLayer")
    def canInsertWaypoint(self, index, rtsLayer):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        if self.targetList.size() > 4:
            pass
        elif self.targetList.contains(rtsLayer):
            pass
        else:
            return True
        return False
    

    # throws Exception
    @java_hints(allbinaryLayer="AllBinaryLayer", cellPosition="GeographicMapCellPosition")
    def addBuildingChase(self, allbinaryLayer, cellPosition):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    # throws Exception
    @java_hints(buildingLayer="BuildingLayer")
    def moveAwayFromBuilding(self, buildingLayer):
        from ab.org.allbinary.game.layer.building.BuildingLayer import BuildingLayer
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        geographicMapCellPosition = self.associatedAdvancedRTSGameLayer.getCurrentGeographicMapCellPosition()
        list_ = buildingLayer.geographicMapCellPositionAreaBase.getOccupyingGeographicMapCellPositionList()
        if list_.contains(geographicMapCellPosition):
            if self.insertWaypoint(0, self.FAKE_WAYPOINT_LAYER):
                self.associatedAdvancedRTSGameLayer.waypointLogHelperP.moveAwayFromBuilding(self.associatedAdvancedRTSGameLayer)
                self.setCurrentTargetLayerInterface(self.FAKE_WAYPOINT_LAYER)
                pathsList = buildingLayer.getMoveOutOfBuildAreaPath(geographicMapCellPosition)
                self.associatedAdvancedRTSGameLayer.setClosestGeographicMapCellHistory(pathsList)
    

    def needToMove(self):
        from ab.org.allbinary.game.layer.SensorActionFactory import SensorActionFactory
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        self.associatedAdvancedRTSGameLayer.waypointLogHelperP.needToMove(self.associatedAdvancedRTSGameLayer, self)
        if java_predicate(self, "isTrackingWaypoint") or self.sensorAction is SensorActionFactory.getInstance().EVADE or (self.currentTargetLayerInterfaceP is not CollidableDestroyableDamageableLayer.getNullInstance() and self.getCurrentTargetDistance() >= self.longWeaponRange + self.currentTargetLayerInterfaceP.getHalfHeight()):
            self.repeatedToLong.setStartTimeTNT()
            return True
        if java_predicate(self.repeatedToLong, "isTimeTNT"):
            message = "Repeating too long: " + (_js if [_js for _js in (self.getMovementLogicAsString(),)][0] is not None else "null")
            ForcedLogUtil.log(message, self.associatedAdvancedRTSGameLayer)
        return False
    

    def getMovementLogicAsString(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append("isTrackingWaypoint: ")
        stringBuffer.appendboolean(java_predicate(self, "isTrackingWaypoint"))
        stringBuffer.append(" sensorAction: ")
        stringBuffer.append(self.sensorAction.name)
        stringBuffer.append(" getCurrentTargetLayerInterface: ")
        stringBuffer.append(StringUtil.getInstance().toString(self.currentTargetLayerInterfaceP))
        if self.currentTargetLayerInterfaceP is not CollidableDestroyableDamageableLayer.getNullInstance():
            stringBuffer.append(" Target Range: ")
            stringBuffer.appendint(self.getCurrentTargetDistance())
            stringBuffer.append(" >= ")
            stringBuffer.appendint(int(self.longWeaponRange + self.currentTargetLayerInterfaceP.getHalfHeight()))
        return unicode(stringBuffer)
    

    def isMovingFromStopped(self):
        return self.movingFromStopped
    

    @java_hints(movingFromStopped="bool")
    def setMovingFromStopped(self, movingFromStopped):
        self.movingFromStopped = movingFromStopped
    

    @java_hints(waypointPathsList="BasicArrayList")
    def setWaypointPathsList(self, waypointPathsList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.waypointPathsListP = waypointPathsList
    

    def getWaypointPathsList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.waypointPathsListP
    

    def isMoving(self):
        return self.moving
    

    @java_hints(moving="bool")
    def setMoving(self, moving):
        self.moving = moving
    

    def isTrackingWaypoint(self):
        return self.trackingWaypoint
    

    def getPossibleTargetList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.possibleTargetList
    

    @java_hints(lastPathGeographicMapCellPosition="GeographicMapCellPosition")
    def setLastPathGeographicMapCellPosition(self, lastPathGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.lastPathGeographicMapCellPosition = lastPathGeographicMapCellPosition
    

    def getLastPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.lastPathGeographicMapCellPosition
    

    @java_hints(currentPathGeographicMapCellPosition="GeographicMapCellPosition")
    def setCurrentPathGeographicMapCellPosition(self, currentPathGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.currentPathGeographicMapCellPosition = currentPathGeographicMapCellPosition
    

    def getCurrentPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.currentPathGeographicMapCellPosition
    

    @java_hints(sensorAction="SensorAction")
    def setSensorAction(self, sensorAction):
        from ab.org.allbinary.game.layer.SensorAction import SensorAction
        self.sensorAction = sensorAction
    

    def getSensorAction(self):
        from ab.org.allbinary.game.layer.SensorAction import SensorAction
        return self.sensorAction
    

    @java_hints(currentTargetLayerInterface="CollidableDestroyableDamageableLayer")
    def setCurrentTargetLayerInterface(self, currentTargetLayerInterface):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.currentTargetLayerInterfaceP = currentTargetLayerInterface
    

    def getCurrentTargetLayerInterface(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        return self.currentTargetLayerInterfaceP
    

    @java_hints(currentTargetDistance="int")
    def setCurrentTargetDistance(self, currentTargetDistance):
        self.currentTargetDistance = currentTargetDistance
    

    def getCurrentTargetDistance(self):
        return self.currentTargetDistance
    

    def getCompleteTimeDelayHelper(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        return self.completeTimeDelayHelper
    

    def getCurrentGeographicMapCellHistory(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        return self.currentGeographicMapCellHistoryP
    

    @java_hints(trackingWaypoint="bool")
    def setTrackingWaypoint(self, trackingWaypoint):
        self.trackingWaypoint = trackingWaypoint
# from org.allbinary.game.input.form.PrimaryWaypointHelper import PrimaryWaypointHelper
# from org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
# from org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
# from org.allbinary.game.layer.SensorAction import SensorAction
# from org.allbinary.game.layer.SensorActionFactory import SensorActionFactory
# from org.allbinary.game.layer.building.BuildingLayer import BuildingLayer
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
from ab.org.allbinary.game.layer.unit.UnitWaypointStrings import UnitWaypointStrings


