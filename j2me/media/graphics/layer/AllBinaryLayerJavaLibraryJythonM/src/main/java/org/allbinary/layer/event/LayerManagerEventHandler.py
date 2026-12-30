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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(layerManagerEventListener="LayerManagerEventListener")
    def addListener(self, layerManagerEventListener):
        if not (self.list_.contains(layerManagerEventListener)):
            self.list_.add(layerManagerEventListener)
    

    def removeAllListeners(self):
        self.list_.clear()
        java_super_call(super(LayerManagerEventHandler, self), "removeAllListeners")
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(LayerManagerEventHandler, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject")
    def fireEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            try:
                layerManagerEventListener = self.list_.objectArray[index]
                layerManagerEventListener.onCreateLayerManagerEvent(eventObject)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        java_super_call(super(LayerManagerEventHandler, self), "fireEvent", eventObject)
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject")
    def fireDeleteEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(self.lockObject):
            index = self.list_.size()
            while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
                try:
                    layerManagerEventListener = self.list_.objectArray[index]
                    layerManagerEventListener.onDeleteLayerManagerEvent(eventObject)
                except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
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
                except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                    self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
                listenerIndex = listenerIndex + 1 if listenerIndex != 2147483647 else -2147483648
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject", eventListenerInterface="EventListenerInterface")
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

