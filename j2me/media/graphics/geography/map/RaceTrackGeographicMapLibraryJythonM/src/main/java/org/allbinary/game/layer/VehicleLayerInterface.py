# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.layer.LayerInterface import LayerInterface
from ab.org.allbinary.game.layer.VehiclePropertiesCompositeInterface import VehiclePropertiesCompositeInterface


# Java interface
@java_inherited_overloads
class VehicleLayerInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(LayerInterface, VehiclePropertiesCompositeInterface))
    

    def getGameKeyEventList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def getSpeedBasicDecimal(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    def isReadyForExplosion(self):
        raise NotImplementedError()
    

    def getRotationAnimationInterface(self):
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        raise NotImplementedError()
    

    @java_hints(animationInterface="RotationAnimation")
    def setRotationAnimationInterface(self, animationInterface):
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        raise NotImplementedError()
    

    def isDestroyed(self):
        raise NotImplementedError()
    

    def isFinish(self):
        raise NotImplementedError()
    

    def getFinalPosition(self):
        raise NotImplementedError()
    

    # throws Exception
    def handleFinish(self):
        raise NotImplementedError()
    

    def getGeographicMapCellPositionTracking(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionTracking import GeographicMapCellPositionTracking
        raise NotImplementedError()
    

    def getGeographicMapCellHistoryArray(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        raise NotImplementedError()
    

    @java_hints(geographicMapCellHistory="list[GeographicMapCellHistory]")
    def setGeographicMapCellHistoryArray(self, geographicMapCellHistory):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        raise NotImplementedError()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.animation.RotationAnimation import RotationAnimation
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPositionTracking import GeographicMapCellPositionTracking


