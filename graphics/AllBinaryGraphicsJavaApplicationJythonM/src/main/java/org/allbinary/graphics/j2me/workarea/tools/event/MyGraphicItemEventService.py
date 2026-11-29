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
    def addListener(listener):
        with MyGraphicItemEventService._lock:
            return MyGraphicItemEventService._addListener_unlocked(listener)

    @staticmethod
    def _addListener_unlocked(listener):
        from ab.java.util.EventListener import EventListener
        MyGraphicItemEventService.listenerList.add((type(listener)), listener)
    

    @staticmethod
    def removeListener(listener):
        with MyGraphicItemEventService._lock:
            return MyGraphicItemEventService._removeListener_unlocked(listener)

    @staticmethod
    def _removeListener_unlocked(listener):
        from ab.java.util.EventListener import EventListener
        MyGraphicItemEventService.listenerList.remove((type(listener)), listener)
    

    # throws Exception
    @staticmethod
    def fire(evt):
        with MyGraphicItemEventService._lock:
            return MyGraphicItemEventService._fire_unlocked(evt)

    @staticmethod
    def _fire_unlocked(evt):
        listeners = MyGraphicItemEventService.listenerList.getListenerList()
        for i in range(0, len(listeners), 2):
            if listeners[i] == type(listeners[i + 1]):
                if evt.getCommand().compareTo(MyGraphicItemEventService.SELECT) == 0:
                    (listeners[i + 1]).highlight(evt)
                elif evt.getCommand().compareTo(MyGraphicItemEventService.DESELECT) == 0:
                    (listeners[i + 1]).deselect(evt)
                elif evt.getCommand().compareTo(MyGraphicItemEventService.DELETE) == 0:
                    (listeners[i + 1]).delete(evt)
                elif evt.getCommand().compareTo(MyGraphicItemEventService.DUPLICATE) == 0:
                    (listeners[i + 1]).duplicate(evt)
                elif evt.getCommand().compareTo(MyGraphicItemEventService.ROTATE) == 0:
                    (listeners[i + 1]).rotate(evt)
# from java.util.EventListener import EventListener
# from javax.swing.event.EventListenerList import EventListenerList


def _MyGraphicItemEventService_listenerList():
    return EventListenerList()

lazy_static(MyGraphicItemEventService, "listenerList", _MyGraphicItemEventService_listenerList)

