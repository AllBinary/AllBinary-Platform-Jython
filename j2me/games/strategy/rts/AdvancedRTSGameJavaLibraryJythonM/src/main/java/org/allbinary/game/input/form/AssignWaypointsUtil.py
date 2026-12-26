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


class AssignWaypointsUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        from ab.org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.WAYPOINT_EVENT = RTSLayerEvent(NullPathFindingLayer.NULL_PATH_FINDING_LAYER)

    def __init__(self):
        AssignWaypointsUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AssignWaypointsUtil.instance
    

    @java_hints(unitLayer="UnitLayer", ownerAdvancedRTSGameLayer="AdvancedRTSGameLayer")
    def set(self, unitLayer, ownerAdvancedRTSGameLayer):
        from ab.org.allbinary.game.input.form.PrimaryWaypointHelper import PrimaryWaypointHelper
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.unit.UnitLayer import UnitLayer
        from ab.org.allbinary.game.layer.unit.UnitWaypointBehavior import UnitWaypointBehavior
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            list_ = ownerAdvancedRTSGameLayer.getWaypointBehavior().getOwnedWaypointList()
            unitWaypointBehavior = unitLayer.getWaypointBehavior()
            for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                ownedWaypointLayer = list_.get(index)
                self.WAYPOINT_EVENT.setRtsLayer(ownedWaypointLayer)
                unitWaypointBehavior.onWaypointEvent(self.WAYPOINT_EVENT)
            waypointLayer = PrimaryWaypointHelper.getInstance().getWaypointLayer()
            if waypointLayer is not NullPathFindingLayer.NULL_PATH_FINDING_LAYER:
                self.WAYPOINT_EVENT.setRtsLayer(waypointLayer)
                unitWaypointBehavior.onWaypointEvent(self.WAYPOINT_EVENT)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "set", e)
# from org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
# from org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
# from org.allbinary.game.layer.unit.UnitLayer import UnitLayer
# from org.allbinary.game.layer.unit.UnitWaypointBehavior import UnitWaypointBehavior
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _AssignWaypointsUtil_instance():
    return AssignWaypointsUtil()

lazy_static(AssignWaypointsUtil, "instance", _AssignWaypointsUtil_instance)

