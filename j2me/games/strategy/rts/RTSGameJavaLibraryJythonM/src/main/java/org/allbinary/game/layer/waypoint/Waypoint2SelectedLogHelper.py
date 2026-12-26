# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.layer.waypoint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.waypoint.Waypoint2LogHelper import Waypoint2LogHelper


@java_inherited_overloads
class Waypoint2SelectedLogHelper(Waypoint2LogHelper):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("positionStrings", None)
        vars(self).setdefault("stringUtil", None)
        vars(self).setdefault("ENEMY_POSSIBLE_TARGET", None)
        vars(self).setdefault("CLOSE_RANGE", None)
        vars(self).setdefault("SENSOR_RANGE", None)
        vars(self).setdefault("ONLY_TARGETS", None)
        vars(self).setdefault("SHORTER_THAN_CURRENT_TARGET_DISTANCE", None)
        vars(self).setdefault("CURRENT_TARGET_DESTROYED", None)
        vars(self).setdefault("CURRENT_TARGET_NOT_AVAILABLE", None)
        vars(self).setdefault("PROCESS_POSSIBLE_TARGET", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        self.logUtil = LogUtil.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.positionStrings = PositionStrings.getInstance()
        self.stringUtil = StringUtil.getInstance()
        self.ENEMY_POSSIBLE_TARGET = " Enemy Possible Target: "
        self.CLOSE_RANGE = "closeRange: "
        self.SENSOR_RANGE = " sensorRange: "
        self.ONLY_TARGETS = " Only Targets: "
        self.SHORTER_THAN_CURRENT_TARGET_DISTANCE = " isShorterThanCurrentTargetDistance: "
        self.CURRENT_TARGET_DESTROYED = " isCurrentTargetDestroyed: "
        self.CURRENT_TARGET_NOT_AVAILABLE = " isCurrentTargetNotAvailable: "
        self.PROCESS_POSSIBLE_TARGET = "selected: processPossibleTarget1"

    def __init__(self):
        Waypoint2SelectedLogHelper._java_defaults(self)
        super(Waypoint2SelectedLogHelper, self).__init__()
        Waypoint2SelectedLogHelper._init_fields(self)
    

    @staticmethod
    def getInstance():
        return Waypoint2SelectedLogHelper.instanceC
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", closeRange="int", sensorRange="int")
    def initRange(self, associatedAdvancedRTSGameLayer, closeRange, sensorRange):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.CLOSE_RANGE)
        stringBuffer.appendint(closeRange)
        stringBuffer.append(self.SENSOR_RANGE)
        stringBuffer.appendint(sensorRange)
        self.logUtil.putF(unicode(stringBuffer), self, "selected: initRange")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", waypointBehaviorBase="WaypointBehaviorBase", layerInterface="PathFindingLayerInterface", anotherTargetDistance="int", isShorterThanCurrentTargetDistance="bool", isCurrentTargetDestroyed="bool")
    def processPossibleTarget(self, associatedAdvancedRTSGameLayer, waypointBehaviorBase, layerInterface, anotherTargetDistance, isShorterThanCurrentTargetDistance, isCurrentTargetDestroyed):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if java_predicate(waypointBehaviorBase, "isWaypointListEmptyOrOnlyTargets") and waypointBehaviorBase.isInSensorRange(layerInterface, anotherTargetDistance):
            stringBuffer = StringMaker()
            stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
            stringBuffer.append(self.ONLY_TARGETS)
            stringBuffer.appendboolean(java_predicate(waypointBehaviorBase, "isWaypointListEmptyOrOnlyTargets"))
            stringBuffer.append(self.SHORTER_THAN_CURRENT_TARGET_DISTANCE)
            stringBuffer.appendboolean(isShorterThanCurrentTargetDistance)
            stringBuffer.append(self.CURRENT_TARGET_DESTROYED)
            stringBuffer.appendboolean(isCurrentTargetDestroyed)
            stringBuffer.append(self.CURRENT_TARGET_NOT_AVAILABLE)
            stringBuffer.appendboolean((waypointBehaviorBase.getCurrentTargetLayerInterface() is None))
            self.logUtil.putF(unicode(stringBuffer), self, self.PROCESS_POSSIBLE_TARGET)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", waypointBehaviorBase="WaypointBehaviorBase", layerInterface="PathFindingLayerInterface", anotherTargetDistance="int")
    def processSetTarget(self, associatedAdvancedRTSGameLayer, waypointBehaviorBase, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(waypointBehaviorBase.getCurrentTargetingStateString())
        stringBuffer.append(self.ENEMY_POSSIBLE_TARGET)
        stringBuffer.append(layerInterface.getName())
        stringBuffer.append(" anotherTargetDistance: ")
        stringBuffer.appendint(anotherTargetDistance)
        self.logUtil.putF(unicode(stringBuffer), self, "selected: processPossibleTarget2")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", waypointBehaviorBase="WaypointBehaviorBase", layerInterface="PathFindingLayerInterface", anotherTargetDistance="int")
    def processPossibleTargetCloser(self, associatedAdvancedRTSGameLayer, waypointBehaviorBase, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(waypointBehaviorBase.getCurrentTargetingStateString())
        stringBuffer.append(self.ENEMY_POSSIBLE_TARGET)
        stringBuffer.append(layerInterface.getName())
        stringBuffer.append(" anotherTargetDistance: ")
        stringBuffer.appendint(anotherTargetDistance)
        self.logUtil.putF(unicode(stringBuffer), self, "selected: processPossibleTarget3")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", waypointBehaviorBase="WaypointBehaviorBase", layerInterface="PathFindingLayerInterface", anotherTargetDistance="int")
    def setTarget(self, associatedAdvancedRTSGameLayer, waypointBehaviorBase, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(waypointBehaviorBase.getName())
        stringBuffer.append(" targeting: ")
        stringBuffer.append(layerInterface.getName())
        stringBuffer.append(" at: ")
        stringBuffer.appendint(anotherTargetDistance)
        stringBuffer.append(" instead of: ")
        stringBuffer.append(waypointBehaviorBase.getCurrentTargetingStateString())
        self.logUtil.putF(unicode(stringBuffer), self, "selected: setTarget")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def setTargetPath(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        self.logUtil.putF("Target Destroyed", self, "selected: setTargetPath")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", waypointBehaviorBase="WaypointBehaviorBase")
    def setTargetPathIgnoreNewPath(self, associatedAdvancedRTSGameLayer, waypointBehaviorBase):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" Set Path To Target: ")
        stringBuffer.append(waypointBehaviorBase.getCurrentTargetLayerInterface().getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.stringUtil.toString(waypointBehaviorBase.getCurrentTargetLayerInterface()))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: setTargetPath")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", waypointBehaviorBase="WaypointBehaviorBase", targetLayer="PathFindingLayerInterface", size="int")
    def processWaypoint(self, associatedAdvancedRTSGameLayer, waypointBehaviorBase, targetLayer, size):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" Size: ")
        stringBuffer.appendint(size)
        stringBuffer.append(" Waypoint: ")
        stringBuffer.append(targetLayer.getName())
        stringBuffer.append(" Target: ")
        stringBuffer.append(self.stringUtil.toString(waypointBehaviorBase.getCurrentTargetLayerInterface()))
        stringBuffer.append(" isTrackingWaypoint: ")
        stringBuffer.appendboolean(java_predicate(waypointBehaviorBase, "isTrackingWaypoint"))
        stringBuffer.append(" WaypointOverridesAttacking: ")
        stringBuffer.appendboolean(java_predicate(waypointBehaviorBase, "isWaypointOverridesAttacking"))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: processWaypoint")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", waypointBehaviorBase="WaypointBehaviorBase")
    def processWaypointTracked(self, associatedAdvancedRTSGameLayer, waypointBehaviorBase):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" currentPathGeographicMapCellPosition: ")
        stringBuffer.append(self.stringUtil.toString(waypointBehaviorBase.getCurrentPathGeographicMapCellPosition()))
        stringBuffer.append(" nextUnvisitedPathGeographicMapCellPosition: ")
        stringBuffer.append(self.stringUtil.toString(waypointBehaviorBase.getNextUnvisitedPathGeographicMapCellPosition()))
        stringBuffer.append(" Tracked: ")
        stringBuffer.append(self.stringUtil.toString(waypointBehaviorBase.getCurrentGeographicMapCellHistory().getTracked()))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: processWaypoint")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", geographicMapCellPosition="GeographicMapCellPosition")
    def processWaypointTrackedVisit(self, associatedAdvancedRTSGameLayer, geographicMapCellPosition):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" Visited: ")
        stringBuffer.append(self.stringUtil.toString(geographicMapCellPosition))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: processWaypoint")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", reason="str")
    def processWaypointTrackedWithoutProgress(self, associatedAdvancedRTSGameLayer, reason):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(reason)), self, "turnTo")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def wander(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        self.logUtil.putF(associatedAdvancedRTSGameLayer.getName(), self, "wander")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def targetDestroyed(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" Target Destroyed")), self, "selected: processTargeting")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", dx="int", dy="int")
    def processTargeting(self, associatedAdvancedRTSGameLayer, dx, dy):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.positionStrings.DX_LABEL)
        stringBuffer.appendint(dx)
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.positionStrings.DY_LABEL)
        stringBuffer.appendint(dy)
        self.logUtil.putF(unicode(stringBuffer), self, "selected: processTargeting")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", dx="int", dy="int")
    def processTargetingNonWayPoint(self, associatedAdvancedRTSGameLayer, dx, dy):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" Targeting Non Waypoint ")
        stringBuffer.append(self.positionStrings.DX_LABEL)
        stringBuffer.appendint(dx)
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.positionStrings.DY_LABEL)
        stringBuffer.appendint(dy)
        self.logUtil.putF(unicode(stringBuffer), self, "selected: processTargeting")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", waypointLayer="PathFindingLayerInterface", reason="str")
    def removeWaypoint(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, waypointLayer, reason):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(unitWaypointBehavior2.getName())
        stringBuffer.append(" remove: ")
        stringBuffer.append(waypointLayer.getName())
        stringBuffer.append(" because: ")
        stringBuffer.append(reason)
        self.logUtil.putF(unicode(stringBuffer), self, "selected: removeWaypoint")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", list_="BasicArrayList")
    def removeWaypointList(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, list_):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(unitWaypointBehavior2.getName())
        stringBuffer.append(" Waypoints: ")
        stringBuffer.append(self.stringUtil.toString(list_))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: removeWaypoint")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def removeWaypointClear(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" Clearing removed waypoint")), self, "selected: removeWaypoint")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def clearTarget(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" Cleared Target")), self, "selected: clearTarget")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", advancedRTSGameLayer="PathFindingLayerInterface")
    def addWaypointFromUser(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" Adding Waypoint to Selected: ")
        stringBuffer.append(advancedRTSGameLayer.getName())
        if advancedRTSGameLayer.getParentLayer() is not None:
            stringBuffer.append(" With Parent: ")
            stringBuffer.append(advancedRTSGameLayer.getParentLayer().getName())
        self.logUtil.putF(unicode(stringBuffer), self, "selected: onWaypointEvent")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def targetMovedSoRetarget(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" - target moved so retargeting")), self, "turnTo")
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _Waypoint2SelectedLogHelper_instanceC():
    return Waypoint2SelectedLogHelper()

lazy_static(Waypoint2SelectedLogHelper, "instanceC", _Waypoint2SelectedLogHelper_instanceC)

