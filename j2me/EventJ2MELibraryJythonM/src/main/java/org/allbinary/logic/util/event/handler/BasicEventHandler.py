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
# package org.allbinary.logic.util.event.handler

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.event.handler.BasicEventHandlerInterface import BasicEventHandlerInterface


class BasicEventHandler(BasicEventHandlerInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.lockObject = object()
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.eventStrings = EventStrings.getInstance()
        if "eventListenerInterfaceList" not in vars(self): self.eventListenerInterfaceList = None
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        BasicEventHandler._init_fields(self)
        self.eventListenerInterfaceList = BasicArrayListD()
    

    def removeAllListeners(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.eventListenerInterfaceList = BasicArrayListD()
    

    @java_hints(vector="BasicArrayList")
    def addListeners(self, vector):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.jsinterop.annotations.JsMethod import JsMethod
        eventListenerInterface = None
        size = vector.size()
        for index in range(0, size):
            eventListenerInterface = vector.get(index)
            self.addListenerInterface(eventListenerInterface)
    

    @java_hints(vector="BasicArrayList")
    def removeListeners(self, vector):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.jsinterop.annotations.JsMethod import JsMethod
        eventListenerInterface = None
        size = vector.size()
        for index in range(0, size):
            eventListenerInterface = vector.get(index)
            self.removeListener(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def addListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if not (self.eventListenerInterfaceList.contains(eventListenerInterface)):
            self.eventListenerInterfaceList.add(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def addListenerInterface(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if not (self.eventListenerInterfaceList.contains(eventListenerInterface)):
            self.eventListenerInterfaceList.add(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.eventListenerInterfaceList.remove(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.eventListenerInterfaceList.remove(eventListenerInterface)
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject")
    def fireEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        eventListenerInterface = None
        index = 0
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.get(index)
                self.process(eventObject, eventListenerInterface)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.eventStrings.FIRE_EVENT, e)
            index = index + 1 if index != 2147483647 else -2147483648
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject", eventListenerInterface="EventListenerInterface")
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        eventListenerInterface.onEvent(eventObject)
    

    def getEventListenerInterfaceListP(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.eventListenerInterfaceList
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        stringBuffer = StringMaker()
        stringBuffer.append(self.eventStrings.TOTAL_LISTENERS)
        stringBuffer.appendint(self.eventListenerInterfaceList.size())
        eventListenerInterface = None
        index = 0
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.get(index)
                stringBuffer.append(self.eventStrings.LISTENER_LABEL)
                stringBuffer.append(unicode(eventListenerInterface))
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.TOSTRING, e)
            index = index + 1 if index != 2147483647 else -2147483648
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty


