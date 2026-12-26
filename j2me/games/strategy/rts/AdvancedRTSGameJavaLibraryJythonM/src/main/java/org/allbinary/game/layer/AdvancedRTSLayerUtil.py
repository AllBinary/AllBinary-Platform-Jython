# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AdvancedRTSLayerUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return AdvancedRTSLayerUtil.instance
    

    @java_hints(baseRaceTrackGeographicMap="BaseRaceTrackGeographicMap")
    def createFakeRTSLayerHashtable(self, baseRaceTrackGeographicMap):
        from ab.org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil
        from ab.org.allbinary.game.layer.waypoint.WorkWaypoint import WorkWaypoint
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = RTSLayerUtil.getInstance().createFakeRTSLayerHashtable(baseRaceTrackGeographicMap)
        hashtable.put(WorkWaypoint.ID, SmallIntegerSingletonFactory.getInstance().getAt(50))
        return hashtable
# from org.allbinary.game.layer.waypoint.WorkWaypoint import WorkWaypoint
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
# from org.allbinary.util.ABHashtable import ABHashtable


def _AdvancedRTSLayerUtil_instance():
    return AdvancedRTSLayerUtil()

lazy_static(AdvancedRTSLayerUtil, "instance", _AdvancedRTSLayerUtil_instance)

