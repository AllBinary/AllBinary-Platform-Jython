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
# package org.allbinary.game.layer.hud.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class GameNotificationEventHandler(BasicEventHandler):
    instance = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("enabled", False)

    def _init_fields(self):
        self.enabled = True
    

    def __init__(self):
        GameNotificationEventHandler._java_defaults(self)
        super(GameNotificationEventHandler, self).__init__()
        GameNotificationEventHandler._init_fields(self)
    

    def removeAllListeners(self):
        with self._lock:
            return GameNotificationEventHandler.__dict__["_removeAllListeners_unlocked"].__get__(self, GameNotificationEventHandler)()

    def _removeAllListeners_unlocked(self):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.logic.util.event.NullEventListener import NullEventListener
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        eventListenerInterface = NullEventListener.NULL_EVENT_LISTENER
        list_ = self.eventListenerInterfaceList
        if list_.size() > 0:
            eventListenerInterface = list_.objectArray[0]
        java_super_call(super(GameNotificationEventHandler, self), "removeAllListeners")
        if eventListenerInterface is not NullEventListener.NULL_EVENT_LISTENER:
            self.addListenerInterface(eventListenerInterface)
    

    @staticmethod
    def getInstance():
        return GameNotificationEventHandler.instance
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject", eventListenerInterface="EventListenerInterface")
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        if not (self.enabled):
            return
        gameNotificationListenerInterface = eventListenerInterface
        gameNotificationListenerInterface.onGameNotificationEvent(eventObject)
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.NullEventListener import NullEventListener
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _GameNotificationEventHandler_instance():
    return GameNotificationEventHandler()

lazy_static(GameNotificationEventHandler, "instance", _GameNotificationEventHandler_instance)

