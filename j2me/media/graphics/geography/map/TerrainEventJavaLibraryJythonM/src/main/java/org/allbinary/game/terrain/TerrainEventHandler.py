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
# package org.allbinary.game.terrain

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class TerrainEventHandler(BasicEventHandler):
    hashtable = None
    def _java_defaults(self):
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def init():
        from ab.org.allbinary.logic.StdUtil import StdUtil
        TerrainEventHandler.hashtable = StdUtil.getInstance().createHashtable()
    

    @staticmethod
    @java_hints(anyType="object")
    def getInstance(anyType):
        eventHandlerCanBeNull = TerrainEventHandler.hashtable.get(anyType)
        if eventHandlerCanBeNull is None:
            eventHandlerCanBeNull = TerrainEventHandler()
            TerrainEventHandler.hashtable.put(anyType, eventHandlerCanBeNull)
        return eventHandlerCanBeNull
    

    def __init__(self):
        TerrainEventHandler._java_defaults(self)
        super(TerrainEventHandler, self).__init__()
        TerrainEventHandler._init_fields(self)
    

    @java_hints(terrainEventListener="TerrainEventListener")
    def addListener(self, terrainEventListener):
        if not (self.list_.contains(terrainEventListener)):
            self.list_.add(terrainEventListener)
    

    def removeAllListeners(self):
        self.list_.clear()
        java_super_call(super(TerrainEventHandler, self), "removeAllListeners")
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(TerrainEventHandler, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject")
    def fireEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            try:
                terrainEventListener = self.list_.get(index)
                terrainEventListener.onTerrainEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        java_super_call(super(TerrainEventHandler, self), "fireEvent", eventObject)
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject", eventListenerInterface="EventListenerInterface")
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        terrainEventListenerInterface = eventListenerInterface
        terrainEventListenerInterface.onTerrainEvent(eventObject)
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _TerrainEventHandler_hashtable():
    from ab.org.allbinary.logic.StdUtil import StdUtil
    from ab.org.allbinary.util.ABHashtable import ABHashtable
    return StdUtil.getInstance().NULL_TABLE

lazy_static(TerrainEventHandler, "hashtable", _TerrainEventHandler_hashtable)

