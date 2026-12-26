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
from ab.org.allbinary.game.input.event.DownGameKeyEventHandlerBase import DownGameKeyEventHandlerBase


@java_inherited_overloads
class DownGameKeyEventHandler(DownGameKeyEventHandlerBase):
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
        return DownGameKeyEventHandler.instance
    

    @java_hints(deviceId="int")
    def getInstanceForDevice(self, deviceId):
        playerInputId = self.playerInputIdFactory.getPlayerForDevice(deviceId)
        return DownGameKeyEventHandler.instanceArray[playerInputId]
    

    @java_hints(playerInputId="int")
    def getInstanceForPlayer(self, playerInputId):
        return DownGameKeyEventHandler.instanceArray[playerInputId]
    

    def __init__(self):
        DownGameKeyEventHandler._java_defaults(self)
        super(DownGameKeyEventHandler, self).__init__()
        DownGameKeyEventHandler._init_fields(self)
    

    def removeAllListeners(self):
        java_super_call(super(DownGameKeyEventHandler, self), "removeAllListeners")
        for index in range((_jw if [_jw for _jw in (len(DownGameKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            DownGameKeyEventHandler.instanceArray[index].removeAllListeners()
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        java_super_call(super(DownGameKeyEventHandler, self), "removeListenerSingleThreaded", eventListenerInterface)
        for index in range((_jw if [_jw for _jw in (len(DownGameKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            DownGameKeyEventHandler.instanceArray[index].removeListenerSingleThreaded(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        with self._lock:
            return DownGameKeyEventHandler.__dict__["_removeListener_unlocked"].__get__(self, DownGameKeyEventHandler)(eventListenerInterface)

    @java_hints(eventListenerInterface="EventListenerInterface")
    def _removeListener_unlocked(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        java_super_call(super(DownGameKeyEventHandler, self), "removeListener", eventListenerInterface)
        for index in range((_jw if [_jw for _jw in (len(DownGameKeyEventHandler.instanceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            DownGameKeyEventHandler.instanceArray[index].removeListener(eventListenerInterface)
# from org.allbinary.game.input.LocalPlayerInputIdFactory import LocalPlayerInputIdFactory
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


def _DownGameKeyEventHandler_instance():
    return DownGameKeyEventHandler()

lazy_static(DownGameKeyEventHandler, "instance", _DownGameKeyEventHandler_instance)

def _DownGameKeyEventHandler_instanceArray():
    from ab.org.allbinary.game.input.event.DownGameKeyEventHandlerBase import DownGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownGameKeyEventHandlerBase import DownGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownGameKeyEventHandlerBase import DownGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownGameKeyEventHandlerBase import DownGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownGameKeyEventHandlerBase import DownGameKeyEventHandlerBase
    from ab.org.allbinary.game.input.event.DownGameKeyEventHandlerBase import DownGameKeyEventHandlerBase
    return [DownGameKeyEventHandlerBase(), DownGameKeyEventHandlerBase(), DownGameKeyEventHandlerBase(), DownGameKeyEventHandlerBase(), DownGameKeyEventHandlerBase(), DownGameKeyEventHandlerBase()]

lazy_static(DownGameKeyEventHandler, "instanceArray", _DownGameKeyEventHandler_instanceArray)

