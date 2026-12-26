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
# package org.allbinary.game.layer.waypoint.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class WaypointEventHandlerFactory(object):
    eventHandlerArray = None
    

    @staticmethod
    @java_hints(groupInterface="Group")
    def getInstance(groupInterface):
        from ab.org.allbinary.game.identification.Group import Group
        groupId = int(groupInterface.getGroupId())
        return WaypointEventHandlerFactory.eventHandlerArray[groupId]
    

    @staticmethod
    def removeAll():
        for index in range((_jw if [_jw for _jw in (len(WaypointEventHandlerFactory.eventHandlerArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            WaypointEventHandlerFactory.eventHandlerArray[index].removeAllListeners()
# from org.allbinary.game.identification.Group import Group


def _WaypointEventHandlerFactory_eventHandlerArray():
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandler import WaypointEventHandler
    return [WaypointEventHandler(), WaypointEventHandler(), WaypointEventHandler(), WaypointEventHandler(), WaypointEventHandler(), WaypointEventHandler(), WaypointEventHandler(), WaypointEventHandler(), WaypointEventHandler(), WaypointEventHandler()]

lazy_static(WaypointEventHandlerFactory, "eventHandlerArray", _WaypointEventHandlerFactory_eventHandlerArray)

