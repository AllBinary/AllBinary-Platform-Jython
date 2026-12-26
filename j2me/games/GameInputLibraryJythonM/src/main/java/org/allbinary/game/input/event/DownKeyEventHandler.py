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
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.event.DownKeyEventHandlerBase import DownKeyEventHandlerBase


@java_inherited_overloads
class DownKeyEventHandler(DownKeyEventHandlerBase):
    instance = None
    instanceArray = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("playerInputIdFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.LocalPlayerInputIdFactory import LocalPlayerInputIdFactory
        self.playerInputIdFactory = LocalPlayerInputIdFactory.getInstance()
    

    @staticmethod
    def getInstance():
        return DownKeyEventHandler.instance
    

    @java_hints(deviceId="int")
    def getInstanceForDevice(self, deviceId):
        playerInputId = self.playerInputIdFactory.getPlayerForDevice(deviceId)
        return DownKeyEventHandler.instanceArray[playerInputId]
    

    @java_hints(playerInputId="int")
    def getInstanceForPlayer(self, playerInputId):
        return DownKeyEventHandler.instanceArray[playerInputId]
    

    def __init__(self):
        DownKeyEventHandler._java_defaults(self)
        super(DownKeyEventHandler, self).__init__()
        DownKeyEventHandler._init_fields(self)
    

    def removeAllListeners(self):
        java_super_call(super(DownKeyEventHandler, self), "removeAllListeners")
        for index in range((_jw if [_jw for _jw in (len(DownKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            DownKeyEventHandler.instanceArray[index].removeAllListeners()
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        java_super_call(super(DownKeyEventHandler, self), "removeListenerSingleThreaded", eventListenerInterface)
        for index in range((_jw if [_jw for _jw in (len(DownKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            DownKeyEventHandler.instanceArray[index].removeListenerSingleThreaded(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        with self._lock:
            return DownKeyEventHandler.__dict__["_removeListener_unlocked"].__get__(self, DownKeyEventHandler)(eventListenerInterface)

    @java_hints(eventListenerInterface="EventListenerInterface")
    def _removeListener_unlocked(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        java_super_call(super(DownKeyEventHandler, self), "removeListener", eventListenerInterface)
        for index in range((_jw if [_jw for _jw in (len(DownKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            DownKeyEventHandler.instanceArray[index].removeListener(eventListenerInterface)
# from org.allbinary.game.input.LocalPlayerInputIdFactory import LocalPlayerInputIdFactory
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


def _DownKeyEventHandler_instance():
    return DownKeyEventHandler()

lazy_static(DownKeyEventHandler, "instance", _DownKeyEventHandler_instance)

def _DownKeyEventHandler_instanceArray():
    from ab.org.allbinary.game.input.event.DownKeyEventHandlerBase import DownKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownKeyEventHandlerBase import DownKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownKeyEventHandlerBase import DownKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownKeyEventHandlerBase import DownKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownKeyEventHandlerBase import DownKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownKeyEventHandlerBase import DownKeyEventHandlerBase
    return [DownKeyEventHandlerBase(), DownKeyEventHandlerBase(), DownKeyEventHandlerBase(), DownKeyEventHandlerBase(), DownKeyEventHandlerBase(), DownKeyEventHandlerBase()]

lazy_static(DownKeyEventHandler, "instanceArray", _DownKeyEventHandler_instanceArray)

