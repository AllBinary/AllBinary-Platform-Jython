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
# package org.allbinary.game.layer.unit

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class UnitWaypointStrings(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.PATHING = "Pathing"
        self.WANDERING = "Order?"
        self.THINKING = "Thinking"
        self.THINKING_ABOUT_TARGET = "Hmmm"
        self.TARGET = "Target"
        self.KILL = "Kill!"
        self.STOP = "Stop"
        self.WAYPOINT_DESTROYED_SHORT = "Uh Oh"
        self.WAYPOINT_DESTROYED = "Waypoint Destroyed"
        self.ALL_VISITED_SHORT = "Arrived"
        self.ALL_VISITED = "All Visited"
        self.ALREADY_THERE_SHORT = "Again?"
        self.ALREADY_THERE = "Already There"
        self.NEXT_PATH_NODE = java_str(CommonLabels.getInstance().NEXT) + " Path Node"
        self._ALL_VISITED_SHORT = " Arrived"
        self._ALREADY_THERE_SHORT = " Again?"
        self.VISITED_MOST_OF_THE_PATH = " visited most of the path"
        self.RETURNING_AS_WAYPOINT_PATH_LIST = " returning as waypointPathsList was runningWaypointPathList"

    def __init__(self):
        UnitWaypointStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return UnitWaypointStrings.instance
# from org.allbinary.string.CommonLabels import CommonLabels


def _UnitWaypointStrings_instance():
    return UnitWaypointStrings()

lazy_static(UnitWaypointStrings, "instance", _UnitWaypointStrings_instance)

