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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.RTSLayerLogHelper import RTSLayerLogHelper


@java_inherited_overloads
class RTSLayerSelectedLogHelper(RTSLayerLogHelper):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("positionStrings", None)
        vars(self).setdefault("TRACKTO_TURNTO", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        self.logUtil = LogUtil.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.positionStrings = PositionStrings.getInstance()
        self.TRACKTO_TURNTO = "trackTo:turnTo"

    def __init__(self):
        RTSLayerSelectedLogHelper._java_defaults(self)
        super(RTSLayerSelectedLogHelper, self).__init__()
        RTSLayerSelectedLogHelper._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RTSLayerSelectedLogHelper.instanceC
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", pathsList="BasicArrayList")
    def setClosestGeographicMapCellHistory(self, associatedAdvancedRTSGameLayer, pathsList):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(CommonLabels.getInstance().START)
        stringBuffer.appendint(pathsList.size())
        stringBuffer.append(" -> ")
        stringBuffer.append(StringUtil.getInstance().toString(pathsList))
        self.logUtil.putF(unicode(stringBuffer), self, "selected: setClosestGeographicMapCellHistory")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", nextUnvisitedPathGeographicMapCellPosition="GeographicMapCellPosition", dx="int", dy="int", reason="str")
    def trackTo(self, associatedAdvancedRTSGameLayer, nextUnvisitedPathGeographicMapCellPosition, dx, dy, reason):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(StringUtil.getInstance().toString(nextUnvisitedPathGeographicMapCellPosition))
        stringBuffer.append(self.positionStrings.DX_LABEL)
        stringBuffer.appendint(dx)
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.positionStrings.DY_LABEL)
        stringBuffer.appendint(dy)
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(reason)
        self.logUtil.putF(unicode(stringBuffer), self, "selected: trackTo")
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", dx="int", dy="int", angleInfo="AngleInfo", angle="int", movementAngle="NamedAngle", evading="bool", targetAngle="int")
    def turnTo(self, associatedAdvancedRTSGameLayer, dx, dy, angleInfo, angle, movementAngle, evading, targetAngle):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        stringBuffer = StringMaker()
        stringBuffer.append(associatedAdvancedRTSGameLayer.getName())
        stringBuffer.append(" steering - ")
        stringBuffer.append(self.positionStrings.DX_LABEL)
        stringBuffer.appendint(dx)
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.positionStrings.DY_LABEL)
        stringBuffer.appendint(dy)
        stringBuffer.append(" angle: ")
        stringBuffer.appendint(angle)
        stringBuffer.append(" movementAngle: ")
        stringBuffer.append(movementAngle.name)
        stringBuffer.append(self.commonSeps.FORWARD_SLASH)
        stringBuffer.appendshort(((int(movementAngle.getValue()) + 32768) % 65536 - 32768))
        if angleInfo is not None:
            angleIncrement = angleInfo.getAngleIncrementInfo().getAngleIncrement()
            stringBuffer.append(" angleIncrement: ")
            stringBuffer.appendshort(angleIncrement)
        stringBuffer.append(" Evading: ")
        stringBuffer.appendboolean(evading)
        self.logUtil.putF(unicode(stringBuffer), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def doneMoving(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - done moving 0,0")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def closeEnough(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - close enough")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def movingLeft(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - allow movingLeft")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def movingRight(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - allow movingRight")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def movingUp(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - allow movingUp")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def movingDown(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - allow movingDown")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def currentMoveEnded(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - correct angle, but movement not needed for current deltas so reseting movement angle")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def evade(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - evade")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def rotateLeft(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - rotating left")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def rotateRight(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - rotating right")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", movementAngle="NamedAngle")
    def handle(self, associatedAdvancedRTSGameLayer, movementAngle):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - movementAngle: ").append(movementAngle.name).append(self.commonSeps.FORWARD_SLASH).appendshort(((int(movementAngle.getValue()) + 32768) % 65536 - 32768))), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def noRotation(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(" steering - Do not rotate")), self, self.TRACKTO_TURNTO)
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", geographicMapCellHistory="GeographicMapCellHistory", currentGeographicMapCellPosition="GeographicMapCellPosition", pathList="BasicArrayList")
    def notOnPath(self, associatedAdvancedRTSGameLayer, geographicMapCellHistory, currentGeographicMapCellPosition, pathList):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringUtil = StringUtil.getInstance()
        self.logUtil.putF(unicode(StringMaker().append(associatedAdvancedRTSGameLayer.getName()).append(CommonSeps.getInstance().SPACE).appendint(int(geographicMapCellHistory.getTotalVisited())).append(CommonSeps.getInstance().SPACE).append(stringUtil.toString(currentGeographicMapCellPosition)).append(" - trying to move but not on path: ").append(stringUtil.toString(pathList))), self, "turnTo")
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.math.NamedAngle import NamedAngle
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _RTSLayerSelectedLogHelper_instanceC():
    return RTSLayerSelectedLogHelper()

lazy_static(RTSLayerSelectedLogHelper, "instanceC", _RTSLayerSelectedLogHelper_instanceC)

