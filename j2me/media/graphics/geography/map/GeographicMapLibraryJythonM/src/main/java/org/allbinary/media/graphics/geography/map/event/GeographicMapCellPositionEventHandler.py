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
# package org.allbinary.media.graphics.geography.map.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class GeographicMapCellPositionEventHandler(BasicEventHandler):
    instance = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return GeographicMapCellPositionEventHandler.instance
    

    def __init__(self):
        GeographicMapCellPositionEventHandler._java_defaults(self)
        super(GeographicMapCellPositionEventHandler, self).__init__()
        GeographicMapCellPositionEventHandler._init_fields(self)
    

    def addListener(self, miniMapLayer):
        from ab.org.allbinary.game.layer.geographic.map.MiniMapLayer import MiniMapLayer
        if not (self.list_.contains(miniMapLayer)):
            self.list_.add(miniMapLayer)
    

    def removeAllListeners(self):
        self.list_.clear()
        java_super_call(super(GeographicMapCellPositionEventHandler, self), "removeAllListeners")
    

    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(GeographicMapCellPositionEventHandler, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    def fireEvent(self, eventObject):
        from ab.org.allbinary.game.layer.geographic.map.MiniMapLayer import MiniMapLayer
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                miniMapLayer = self.list_.get(index)
                miniMapLayer.onGeographicMapCellPositionEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        java_super_call(super(GeographicMapCellPositionEventHandler, self), "fireEvent", eventObject)
    

    # throws Exception
    def fireRemoveEvent(self, eventObject):
        with self._lock:
            return GeographicMapCellPositionEventHandler.__dict__["_fireRemoveEvent_unlocked"].__get__(self, GeographicMapCellPositionEventHandler)(eventObject)

    def _fireRemoveEvent_unlocked(self, eventObject):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.geographic.map.MiniMapLayer import MiniMapLayer
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        list_ = self.eventListenerInterfaceList
        index = self.list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                miniMapLayer = self.list_.get(index)
                miniMapLayer.onRemoveGeographicMapCellPositionEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        eventListenerInterface = None
        geographicMapCellPositionEventListenerInterface = None
        size = list_.size()
        for index in range(0, size):
            try:
                eventListenerInterface = list_.get(index)
                geographicMapCellPositionEventListenerInterface = (eventListenerInterface)
                geographicMapCellPositionEventListenerInterface.onRemoveGeographicMapCellPositionEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
    

    # throws Exception
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        geographicMapCellPositionEventListenerInterface = (eventListenerInterface)
        geographicMapCellPositionEventListenerInterface.onGeographicMapCellPositionEvent(eventObject)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.game.layer.geographic.map.MiniMapLayer import MiniMapLayer
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings


def _GeographicMapCellPositionEventHandler_instance():
    return GeographicMapCellPositionEventHandler()

lazy_static(GeographicMapCellPositionEventHandler, "instance", _GeographicMapCellPositionEventHandler_instance)

