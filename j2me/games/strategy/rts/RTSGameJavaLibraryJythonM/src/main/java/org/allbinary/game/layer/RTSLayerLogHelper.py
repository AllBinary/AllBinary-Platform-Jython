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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RTSLayerLogHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return RTSLayerLogHelper.instance
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", pathsList="BasicArrayList")
    def setClosestGeographicMapCellHistory(self, associatedAdvancedRTSGameLayer, pathsList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", nextUnvisitedPathGeographicMapCellPosition="GeographicMapCellPosition", dx="int", dy="int", reason="str")
    def trackTo(self, associatedAdvancedRTSGameLayer, nextUnvisitedPathGeographicMapCellPosition, dx, dy, reason):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", dx="int", dy="int", angleInfo="AngleInfo", angle="int", movementAngle="NamedAngle", evading="bool", targetAngle="int")
    def turnTo(self, associatedAdvancedRTSGameLayer, dx, dy, angleInfo, angle, movementAngle, evading, targetAngle):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def doneMoving(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def closeEnough(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def movingLeft(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def movingRight(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def movingUp(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def movingDown(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def currentMoveEnded(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def evade(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def rotateLeft(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def rotateRight(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", movementAngle="NamedAngle")
    def handle(self, associatedAdvancedRTSGameLayer, movementAngle):
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def noRotation(self, associatedAdvancedRTSGameLayer):
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", geographicMapCellHistory="GeographicMapCellHistory", currentGeographicMapCellPosition="GeographicMapCellPosition", pathList="BasicArrayList")
    def notOnPath(self, associatedAdvancedRTSGameLayer, geographicMapCellHistory, currentGeographicMapCellPosition, pathList):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.math.NamedAngle import NamedAngle
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _RTSLayerLogHelper_instance():
    return RTSLayerLogHelper()

lazy_static(RTSLayerLogHelper, "instance", _RTSLayerLogHelper_instance)

