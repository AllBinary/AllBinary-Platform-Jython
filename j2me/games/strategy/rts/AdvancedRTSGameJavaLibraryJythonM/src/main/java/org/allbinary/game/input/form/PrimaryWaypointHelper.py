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
# package org.allbinary.game.input.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PrimaryWaypointHelper(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        self.waypointLayer = NullPathFindingLayer.NULL_PATH_FINDING_LAYER
    

    @staticmethod
    def getInstance():
        return PrimaryWaypointHelper.instance
    

    def __init__(self):
        PrimaryWaypointHelper._init_fields(self)
    

    def getWaypointLayer(self):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        return self.waypointLayer
    

    @java_hints(waypointLayer="WaypointLayer")
    def setWaypointLayer(self, waypointLayer):
        from ab.org.allbinary.game.layer.waypoint.WaypointLayer import WaypointLayer
        self.waypointLayer = waypointLayer
# from org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.waypoint.WaypointLayer import WaypointLayer


def _PrimaryWaypointHelper_instance():
    return PrimaryWaypointHelper()

lazy_static(PrimaryWaypointHelper, "instance", _PrimaryWaypointHelper_instance)

