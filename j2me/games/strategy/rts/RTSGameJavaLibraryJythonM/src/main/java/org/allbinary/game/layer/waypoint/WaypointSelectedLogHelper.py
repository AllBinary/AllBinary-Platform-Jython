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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.waypoint.WaypointLogHelper import WaypointLogHelper


@java_inherited_overloads
class WaypointSelectedLogHelper(WaypointLogHelper):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("stringUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil = LogUtil.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.stringUtil = StringUtil.getInstance()

    def __init__(self):
        WaypointSelectedLogHelper._java_defaults(self)
        super(WaypointSelectedLogHelper, self).__init__()
        WaypointSelectedLogHelper._init_fields(self)
    

    @staticmethod
    def getInstance():
        return WaypointSelectedLogHelper.instanceC
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", advancedRTSGameLayer="PathFindingLayerInterface")
    def onWaypointEvent(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" onWaypointEvent: ")
        stringBuffer.append(advancedRTSGameLayer.getName())
        if advancedRTSGameLayer.getParentLayer() is not None:
            stringBuffer.append(" With Parent: ")
            stringBuffer.append(advancedRTSGameLayer.getParentLayer().getName())
        self.logUtil.putF(unicode(stringBuffer), self, "onWaypointEvent")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", advancedRTSGameLayer="PathFindingLayerInterface")
    def addWaypointFromBuilding(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" Adding Waypoint: ")
        stringBuffer.append(advancedRTSGameLayer.getName())
        if advancedRTSGameLayer.getParentLayer() is not None:
            stringBuffer.append(" With Parent: ")
            stringBuffer.append(advancedRTSGameLayer.getParentLayer().getName())
        self.logUtil.putF(unicode(stringBuffer), self, "selected: onWaypointEvent")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", advancedRTSGameLayer="PathFindingLayerInterface", list_="BasicArrayList")
    def addWaypointFromBuildingList(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer, list_):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" Waypoints: ")
        stringBuffer.append(self.stringUtil.toString(list_))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: onWaypointEvent")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", index="int", rtsLayer="CollidableDestroyableDamageableLayer", waypointName="str")
    def insertWaypoint(self, associatedAdvancedRTSGameLayer, index, rtsLayer, waypointName):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(waypointName)
        stringBuffer.append(" Insert: ")
        stringBuffer.append(rtsLayer.getName())
        stringBuffer.append(" for Waypoint: ")
        self.logUtil.putF(unicode(stringBuffer), self, "selected: insertWaypoint")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", index="int", rtsLayer="CollidableDestroyableDamageableLayer", waypointName="str", list_="BasicArrayList")
    def insertWaypointList(self, associatedAdvancedRTSGameLayer, index, rtsLayer, waypointName, list_):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(waypointName)
        stringBuffer.append(" Insert: ")
        stringBuffer.append(rtsLayer.getName())
        stringBuffer.append(" Waypoints: ")
        stringBuffer.append(self.stringUtil.toString(list_))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: insertWaypoint")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", pathsList="BasicArrayList")
    def setRandomGeographicMapCellHistoryList(self, associatedAdvancedRTSGameLayer, pathsList):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = pathsList.size()
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(CommonLabels.getInstance().START)
        stringBuffer.appendint(size)
        stringBuffer.append(" -> ")
        stringBuffer.append(self.stringUtil.toString(pathsList))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: setRandomGeographicMapCellHistory")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def moveAwayFromBuilding(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" Trying to move away from building")), self, "selected: moveAwayFromBuilding")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior="WaypointBehaviorBase")
    def needToMove(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(unitWaypointBehavior.getMovementLogicAsString())), self, "needToMove")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def setRandomGeographicMapCellHistory(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" pathsList is null")), self, "setRandomGeographicMapCellHistory")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", existingCurrentPathGeographicMapCellPosition="GeographicMapCellPosition", currentPathGeographicMapCellPosition="GeographicMapCellPosition")
    def setCurrentPathGeographicMapCellPosition(self, associatedAdvancedRTSGameLayer, existingCurrentPathGeographicMapCellPosition, currentPathGeographicMapCellPosition):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        if existingCurrentPathGeographicMapCellPosition is None:
            self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" currentPathGeographicMapCellPosition: ").append(self.stringUtil.toString(currentPathGeographicMapCellPosition))), self, "setCurrentPathGeographicMapCellPosition")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", existingNextUnvisitedPathGeographicMapCellPosition="GeographicMapCellPosition", nextUnvisitedPathGeographicMapCellPosition="GeographicMapCellPosition")
    def setNextUnvisitedPathGeographicMapCellPosition(self, associatedAdvancedRTSGameLayer, existingNextUnvisitedPathGeographicMapCellPosition, nextUnvisitedPathGeographicMapCellPosition):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        if existingNextUnvisitedPathGeographicMapCellPosition is not nextUnvisitedPathGeographicMapCellPosition:
            self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" nextUnvisitedPathGeographicMapCellPosition: ").append(self.stringUtil.toString(nextUnvisitedPathGeographicMapCellPosition))), self, "setNextUnvisitedPathGeographicMapCellPosition")
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _WaypointSelectedLogHelper_instanceC():
    return WaypointSelectedLogHelper()

lazy_static(WaypointSelectedLogHelper, "instanceC", _WaypointSelectedLogHelper_instanceC)

