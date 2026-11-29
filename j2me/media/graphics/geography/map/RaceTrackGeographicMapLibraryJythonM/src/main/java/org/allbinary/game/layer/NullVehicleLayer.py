# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
from ab.org.allbinary.game.layer.VehicleLayerInterface import VehicleLayerInterface


class NullVehicleLayer(VehicleLayerInterface):
    NULL_VEHICLE_LAYER = None
    

    def getName(self):
        raise RuntimeError()
    

    def getGroupInterface(self):
        from ab.org.allbinary.game.identification.Group import Group
        raise RuntimeError()
    

    def setPosition(self, x, y, z):
        raise RuntimeError()
    

    def getHeight(self):
        raise RuntimeError()
    

    def getWidth(self):
        raise RuntimeError()
    

    def getHalfHeight(self):
        raise RuntimeError()
    

    def getHalfWidth(self):
        raise RuntimeError()
    

    def getXP(self):
        raise RuntimeError()
    

    def getYP(self):
        raise RuntimeError()
    

    def getZP(self):
        raise RuntimeError()
    

    def getX2(self):
        raise RuntimeError()
    

    def getY2(self):
        raise RuntimeError()
    

    def getZ2(self):
        raise RuntimeError()
    

    def isVisible(self):
        raise RuntimeError()
    

    def moveDXYZ(self, dx, dy, dz):
        raise RuntimeError()
    

    def setVisible(self, visible):
        raise RuntimeError()
    

    def implmentsTickableInterface(self):
        raise RuntimeError()
    

    def implmentsCollidableInterface(self):
        raise RuntimeError()
    

    def implmentsGameInputInterface(self):
        raise RuntimeError()
    

    def implmentsArtificialIntelligenceCompositeInterface(self):
        raise RuntimeError()
    

    def getType(self):
        raise RuntimeError()
    

    def getVehicleProperties(self):
        raise RuntimeError()
    

    def getGameKeyEventList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    def getSpeedBasicDecimal(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise RuntimeError()
    

    def isReadyForExplosion(self):
        raise RuntimeError()
    

    def getRotationAnimationInterface(self):
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        raise RuntimeError()
    

    def setRotationAnimationInterface(self, animationInterface):
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        raise RuntimeError()
    

    def isDestroyed(self):
        raise RuntimeError()
    

    def isFinish(self):
        raise RuntimeError()
    

    def getFinalPosition(self):
        raise RuntimeError()
    

    # throws Exception
    def handleFinish(self):
        raise RuntimeError()
    

    def getGeographicMapCellPositionTracking(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionTracking import GeographicMapCellPositionTracking
        raise RuntimeError()
    

    def getGeographicMapCellHistoryArray(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        raise RuntimeError()
    

    def setGeographicMapCellHistoryArray(self, geographicMapCellHistory):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        raise RuntimeError()
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.RotationAnimation import RotationAnimation
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPositionTracking import GeographicMapCellPositionTracking
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _NullVehicleLayer_NULL_VEHICLE_LAYER():
    return NullVehicleLayer()

lazy_static(NullVehicleLayer, "NULL_VEHICLE_LAYER", _NullVehicleLayer_NULL_VEHICLE_LAYER)

