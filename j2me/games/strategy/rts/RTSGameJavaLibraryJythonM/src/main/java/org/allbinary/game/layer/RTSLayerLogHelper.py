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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class RTSLayerLogHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return RTSLayerLogHelper.instance
    

    def setClosestGeographicMapCellHistory(self, associatedAdvancedRTSGameLayer, pathsList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    def trackTo(self, associatedAdvancedRTSGameLayer, nextUnvisitedPathGeographicMapCellPosition, dx, dy, reason):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    def turnTo(self, associatedAdvancedRTSGameLayer, dx, dy, angleInfo, angle, movementAngle, evading, targetAngle):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        pass
    

    def doneMoving(self, associatedAdvancedRTSGameLayer):
        pass
    

    def closeEnough(self, associatedAdvancedRTSGameLayer):
        pass
    

    def movingLeft(self, associatedAdvancedRTSGameLayer):
        pass
    

    def movingRight(self, associatedAdvancedRTSGameLayer):
        pass
    

    def movingUp(self, associatedAdvancedRTSGameLayer):
        pass
    

    def movingDown(self, associatedAdvancedRTSGameLayer):
        pass
    

    def currentMoveEnded(self, associatedAdvancedRTSGameLayer):
        pass
    

    def evade(self, associatedAdvancedRTSGameLayer):
        pass
    

    def rotateLeft(self, associatedAdvancedRTSGameLayer):
        pass
    

    def rotateRight(self, associatedAdvancedRTSGameLayer):
        pass
    

    def handle(self, associatedAdvancedRTSGameLayer, movementAngle):
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        pass
    

    def noRotation(self, associatedAdvancedRTSGameLayer):
        pass
    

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

