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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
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
    

    def getInstanceForDevice(self, deviceId):
        playerInputId = self.playerInputIdFactory.getPlayerForDevice(deviceId)
        return UpGameKeyEventHandler.instanceArray[playerInputId]
    

    def getInstanceForPlayer(self, playerInputId):
        return UpGameKeyEventHandler.instanceArray[playerInputId]
    

    def __init__(self):
        UpGameKeyEventHandler._java_defaults(self)
        super(UpGameKeyEventHandler, self).__init__()
        UpGameKeyEventHandler._init_fields(self)
    

    def removeAllListeners(self):
        java_super_call(super(UpGameKeyEventHandler, self), "removeAllListeners")
        for index in range(len(UpGameKeyEventHandler.instanceArray) - 1, 0 - 1, -1):
            UpGameKeyEventHandler.instanceArray[index].removeAllListeners()
    

    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        java_super_call(super(UpGameKeyEventHandler, self), "removeListenerSingleThreaded", eventListenerInterface)
        for index in range(len(UpGameKeyEventHandler.instanceArray) - 1, 0 - 1, -1):
            UpGameKeyEventHandler.instanceArray[index].removeListenerSingleThreaded(eventListenerInterface)
    

    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        java_super_call(super(UpGameKeyEventHandler, self), "removeListener", eventListenerInterface)
        for index in range(len(UpGameKeyEventHandler.instanceArray) - 1, 0 - 1, -1):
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

