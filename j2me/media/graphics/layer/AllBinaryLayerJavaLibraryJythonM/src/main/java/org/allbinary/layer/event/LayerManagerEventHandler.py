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
# package org.allbinary.layer.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class LayerManagerEventHandler(BasicEventHandler):
    instance = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("list_", None)
        vars(self).setdefault("CREATE", None)
        vars(self).setdefault("DELETE", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
        self.CREATE = "Create"
        self.DELETE = "Delete"
    

    @staticmethod
    def getInstance():
        return LayerManagerEventHandler.instance
    

    def __init__(self):
        LayerManagerEventHandler._java_defaults(self)
        super(LayerManagerEventHandler, self).__init__()
        LayerManagerEventHandler._init_fields(self)
    

    def addListener(self, layerManagerEventListener):
        if not (self.list_.contains(layerManagerEventListener)):
            self.list_.add(layerManagerEventListener)
    

    def removeAllListeners(self):
        self.list_.clear()
        java_super_call(super(LayerManagerEventHandler, self), "removeAllListeners")
    

    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(LayerManagerEventHandler, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    def fireEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                layerManagerEventListener = self.list_.objectArray[index]
                layerManagerEventListener.onCreateLayerManagerEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        java_super_call(super(LayerManagerEventHandler, self), "fireEvent", eventObject)
    

    # throws Exception
    def fireDeleteEvent(self, eventObject):
        with self._lock:
            return LayerManagerEventHandler.__dict__["_fireDeleteEvent_unlocked"].__get__(self, LayerManagerEventHandler)(eventObject)

    def _fireDeleteEvent_unlocked(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        index = self.list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                layerManagerEventListener = self.list_.objectArray[index]
                layerManagerEventListener.onDeleteLayerManagerEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        eventListenerInterfaceList = self.eventListenerInterfaceList
        eventListenerInterface = None
        layerManagerEventListenerInterface = None
        listenerIndex = 0
        while listenerIndex < eventListenerInterfaceList.size():
            try:
                eventListenerInterface = eventListenerInterfaceList.objectArray[listenerIndex]
                layerManagerEventListenerInterface = (eventListenerInterface)
                layerManagerEventListenerInterface.onDeleteLayerManagerEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
            listenerIndex += 1
    

    # throws Exception
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        layerManagerEventListenerInterface = (eventListenerInterface)
        layerManagerEventListenerInterface.onCreateLayerManagerEvent(eventObject)
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _LayerManagerEventHandler_instance():
    return LayerManagerEventHandler()

lazy_static(LayerManagerEventHandler, "instance", _LayerManagerEventHandler_instance)

