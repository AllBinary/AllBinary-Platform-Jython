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
# package org.allbinary.graphics.j2me.workarea.canvas.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MyCanvasEventService(object):
    listenerList = None
    DELETE = "delete"
    DUPLICATE = "duplicate"
    SELECT = "select"
    ROTATE = "rotate"
    EXPLODE = "explode"
    AUTOEXPLODE = "autoExplode"
    CENTER = "center"
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(listener="MyCanvasEventListener")
    def addListener(listener):
        with MyCanvasEventService._lock:
            return MyCanvasEventService._addListener_unlocked(listener)

    @staticmethod
    @java_hints(listener="MyCanvasEventListener")
    def _addListener_unlocked(listener):
        from ab.java.util.EventListener import EventListener
        MyCanvasEventService.listenerList.add((type(listener)), listener)
    

    @staticmethod
    @java_hints(listener="MyCanvasEventListener")
    def removeListener(listener):
        with MyCanvasEventService._lock:
            return MyCanvasEventService._removeListener_unlocked(listener)

    @staticmethod
    @java_hints(listener="MyCanvasEventListener")
    def _removeListener_unlocked(listener):
        from ab.java.util.EventListener import EventListener
        MyCanvasEventService.listenerList.remove((type(listener)), listener)
    

    # throws Exception
    @staticmethod
    @java_hints(evt="MyCanvasEvent")
    def fire(evt):
        with MyCanvasEventService._lock:
            return MyCanvasEventService._fire_unlocked(evt)

    @staticmethod
    @java_hints(evt="MyCanvasEvent")
    def _fire_unlocked(evt):
        listeners = MyCanvasEventService.listenerList.getListenerList()
        for i in range(0, len(listeners), 2):
            if listeners[i] == type(listeners[i + 1]):
                if java_compare_to(evt.getCommand(), MyCanvasEventService.DELETE) == 0:
                    (listeners[i + 1]).delete(evt)
                elif java_compare_to(evt.getCommand(), MyCanvasEventService.DUPLICATE) == 0:
                    (listeners[i + 1]).duplicate(evt)
                elif java_compare_to(evt.getCommand(), MyCanvasEventService.SELECT) == 0:
                    (listeners[i + 1]).select(evt)
                elif java_compare_to(evt.getCommand(), MyCanvasEventService.ROTATE) == 0:
                    (listeners[i + 1]).rotate(evt)
                elif java_compare_to(evt.getCommand(), MyCanvasEventService.EXPLODE) == 0:
                    (listeners[i + 1]).explode(evt)
                elif java_compare_to(evt.getCommand(), MyCanvasEventService.AUTOEXPLODE) == 0:
                    (listeners[i + 1]).autoExplode(evt)
                elif java_compare_to(evt.getCommand(), MyCanvasEventService.CENTER) == 0:
                    (listeners[i + 1]).center(evt)
# from java.util.EventListener import EventListener
# from javax.swing.event.EventListenerList import EventListenerList


def _MyCanvasEventService_listenerList():
    return EventListenerList()

lazy_static(MyCanvasEventService, "listenerList", _MyCanvasEventService_listenerList)

