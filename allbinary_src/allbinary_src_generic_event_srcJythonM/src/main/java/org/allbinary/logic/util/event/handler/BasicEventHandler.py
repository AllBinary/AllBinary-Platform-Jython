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
import threading
from ab.org.allbinary.logic.util.event.handler.BasicEventHandlerInterface import BasicEventHandlerInterface


class BasicEventHandler(BasicEventHandlerInterface):
    PERFORMANCE_MESSAGE = "Use Custom onEvent Methods for needed optimization"
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "eventListenerInterfaceList" not in vars(self): self.eventListenerInterfaceList = None
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        BasicEventHandler._init_fields(self)
        self.eventListenerInterfaceList = BasicArrayListD()
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        stringBuffer = StringMaker()
        LISTENER = " Listener: "
        stringBuffer.append("Total Listeners: ")
        stringBuffer.appendint(self.eventListenerInterfaceList.size())
        eventListenerInterface = None
        index = 0
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.objectArray[index]
                stringBuffer.append(LISTENER)
                stringBuffer.append(StringUtil.getInstance().toString(eventListenerInterface))
            except Exception as e:
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.TOSTRING, e)
            index = index + 1 if index != 2147483647 else -2147483648
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def removeAllListeners(self):
        with self._lock:
            return BasicEventHandler.__dict__["_removeAllListeners_unlocked"].__get__(self, BasicEventHandler)()

    def _removeAllListeners_unlocked(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.eventListenerInterfaceList = BasicArrayListD()
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def addListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        if not (self.eventListenerInterfaceList.contains(eventListenerInterface)):
            self.eventListenerInterfaceList.add(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def addListenerInterface(self, eventListenerInterface):
        with self._lock:
            return BasicEventHandler.__dict__["_addListenerInterface_unlocked"].__get__(self, BasicEventHandler)(eventListenerInterface)

    @java_hints(eventListenerInterface="EventListenerInterface")
    def _addListenerInterface_unlocked(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        if not (self.eventListenerInterfaceList.contains(eventListenerInterface)):
            self.eventListenerInterfaceList.add(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.eventListenerInterfaceList.remove(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        with self._lock:
            return BasicEventHandler.__dict__["_removeListener_unlocked"].__get__(self, BasicEventHandler)(eventListenerInterface)

    @java_hints(eventListenerInterface="EventListenerInterface")
    def _removeListener_unlocked(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.eventListenerInterfaceList.remove(eventListenerInterface)
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject")
    def fireEvent(self, eventObject):
        with self._lock:
            return BasicEventHandler.__dict__["_fireEvent_unlocked"].__get__(self, BasicEventHandler)(eventObject)

    @java_hints(eventObject="AllBinaryEventObject")
    def _fireEvent_unlocked(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        index = 0
        eventListenerInterface = None
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.objectArray[index]
                self.process(eventObject, eventListenerInterface)
            except Exception as e:
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
            index = index + 1 if index != 2147483647 else -2147483648
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject", eventListenerInterface="EventListenerInterface")
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        eventListenerInterface.onEvent(eventObject)
    

    def getEventListenerInterfaceListP(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.eventListenerInterfaceList
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


