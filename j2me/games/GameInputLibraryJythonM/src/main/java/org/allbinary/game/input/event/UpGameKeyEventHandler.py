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
# package org.allbinary.game.input.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.event.UpGameKeyEventHandlerBase import UpGameKeyEventHandlerBase


@java_inherited_overloads
class UpGameKeyEventHandler(UpGameKeyEventHandlerBase):
    instance = None
    instanceArray = None
    def _java_defaults(self):
        vars(self).setdefault("playerInputIdFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.LocalPlayerInputIdFactory import LocalPlayerInputIdFactory
        self.playerInputIdFactory = LocalPlayerInputIdFactory.getInstance()
    

    @staticmethod
    def getInstance():
        return UpGameKeyEventHandler.instance
    

    @java_hints(deviceId="int")
    def getInstanceForDevice(self, deviceId):
        playerInputId = self.playerInputIdFactory.getPlayerForDevice(deviceId)
        return UpGameKeyEventHandler.instanceArray[playerInputId]
    

    @java_hints(playerInputId="int")
    def getInstanceForPlayer(self, playerInputId):
        return UpGameKeyEventHandler.instanceArray[playerInputId]
    

    def __init__(self):
        UpGameKeyEventHandler._java_defaults(self)
        super(UpGameKeyEventHandler, self).__init__()
        UpGameKeyEventHandler._init_fields(self)
    

    def removeAllListeners(self):
        java_super_call(super(UpGameKeyEventHandler, self), "removeAllListeners")
        for index in range((_jw if [_jw for _jw in (len(UpGameKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            UpGameKeyEventHandler.instanceArray[index].removeAllListeners()
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        java_super_call(super(UpGameKeyEventHandler, self), "removeListenerSingleThreaded", eventListenerInterface)
        for index in range((_jw if [_jw for _jw in (len(UpGameKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            UpGameKeyEventHandler.instanceArray[index].removeListenerSingleThreaded(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        java_super_call(super(UpGameKeyEventHandler, self), "removeListener", eventListenerInterface)
        for index in range((_jw if [_jw for _jw in (len(UpGameKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            UpGameKeyEventHandler.instanceArray[index].removeListener(eventListenerInterface)
# from org.allbinary.game.input.LocalPlayerInputIdFactory import LocalPlayerInputIdFactory
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


def _UpGameKeyEventHandler_instance():
    return UpGameKeyEventHandler()

lazy_static(UpGameKeyEventHandler, "instance", _UpGameKeyEventHandler_instance)

def _UpGameKeyEventHandler_instanceArray():
    from ab.org.allbinary.game.input.event.UpGameKeyEventHandlerBase import UpGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.UpGameKeyEventHandlerBase import UpGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.UpGameKeyEventHandlerBase import UpGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.UpGameKeyEventHandlerBase import UpGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.UpGameKeyEventHandlerBase import UpGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.UpGameKeyEventHandlerBase import UpGameKeyEventHandlerBase
    return [UpGameKeyEventHandlerBase(), UpGameKeyEventHandlerBase(), UpGameKeyEventHandlerBase(), UpGameKeyEventHandlerBase(), UpGameKeyEventHandlerBase(), UpGameKeyEventHandlerBase()]

lazy_static(UpGameKeyEventHandler, "instanceArray", _UpGameKeyEventHandler_instanceArray)

