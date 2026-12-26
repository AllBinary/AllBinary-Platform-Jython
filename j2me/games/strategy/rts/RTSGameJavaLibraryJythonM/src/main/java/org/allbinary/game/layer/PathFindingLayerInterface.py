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
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.combat.destroy.DestroyableInterface import DestroyableInterface
from ab.org.allbinary.game.identification.GroupInterfaceCompositeInterface import GroupInterfaceCompositeInterface
from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
from ab.org.allbinary.game.layer.waypoint.WaypointLayerInterface import WaypointLayerInterface


# Java interface
@java_inherited_overloads
class PathFindingLayerInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(WaypointLayerInterface, GameKeyEventSourceInterface, GroupInterfaceCompositeInterface, DestroyableInterface))
    

    # throws Exception
    def getEndGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def shouldHandleStartSameAsEnd(self):
        raise NotImplementedError()
    

    def getGeographicMapCellPositionArea(self):
        raise NotImplementedError()
    

    def getHudPaintable(self):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(ownerLayer="PathFindingLayerInterface")
    def handleCost(self, ownerLayer):
        raise NotImplementedError()
    

    def getParentLayer(self):
        raise NotImplementedError()
    

    def getRTSLayer2LogHelper(self):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(targetGameLayer="PathFindingLayerInterface")
    def setTarget(self, targetGameLayer):
        raise NotImplementedError()
# from org.allbinary.util.BasicArrayList import BasicArrayList


