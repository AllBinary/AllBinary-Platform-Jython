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
# package org.allbinary.graphics.j2me.workarea.tools.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MyGraphicItemEventService(object):
    listenerList = None
    DELETE = "delete"
    DESELECT = "deselect"
    SELECT = "select"
    DUPLICATE = "duplicate"
    ROTATE = "rotate"
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(listener="MyGraphicItemEventListener")
    def addListener(listener):
        with MyGraphicItemEventService._lock:
            return MyGraphicItemEventService._addListener_unlocked(listener)

    @staticmethod
    @java_hints(listener="MyGraphicItemEventListener")
    def _addListener_unlocked(listener):
        from ab.java.util.EventListener import EventListener
        MyGraphicItemEventService.listenerList.add((type(listener)), listener)
    

    @staticmethod
    @java_hints(listener="MyGraphicItemEventListener")
    def removeListener(listener):
        with MyGraphicItemEventService._lock:
            return MyGraphicItemEventService._removeListener_unlocked(listener)

    @staticmethod
    @java_hints(listener="MyGraphicItemEventListener")
    def _removeListener_unlocked(listener):
        from ab.java.util.EventListener import EventListener
        MyGraphicItemEventService.listenerList.remove((type(listener)), listener)
    

    # throws Exception
    @staticmethod
    @java_hints(evt="MyGraphicItemEvent")
    def fire(evt):
        with MyGraphicItemEventService._lock:
            return MyGraphicItemEventService._fire_unlocked(evt)

    @staticmethod
    @java_hints(evt="MyGraphicItemEvent")
    def _fire_unlocked(evt):
        listeners = MyGraphicItemEventService.listenerList.getListenerList()
        for i in range(0, len(listeners), 2):
            if listeners[i] == type(listeners[i + 1]):
                if java_compare_to(evt.getCommand(), MyGraphicItemEventService.SELECT) == 0:
                    (listeners[i + 1]).highlight(evt)
                elif java_compare_to(evt.getCommand(), MyGraphicItemEventService.DESELECT) == 0:
                    (listeners[i + 1]).deselect(evt)
                elif java_compare_to(evt.getCommand(), MyGraphicItemEventService.DELETE) == 0:
                    (listeners[i + 1]).delete(evt)
                elif java_compare_to(evt.getCommand(), MyGraphicItemEventService.DUPLICATE) == 0:
                    (listeners[i + 1]).duplicate(evt)
                elif java_compare_to(evt.getCommand(), MyGraphicItemEventService.ROTATE) == 0:
                    (listeners[i + 1]).rotate(evt)
# from java.util.EventListener import EventListener
# from javax.swing.event.EventListenerList import EventListenerList


def _MyGraphicItemEventService_listenerList():
    return EventListenerList()

lazy_static(MyGraphicItemEventService, "listenerList", _MyGraphicItemEventService_listenerList)

