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
# package org.allbinary.game.input.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class DownKeyEventHandlerBase(BasicEventHandler):
    TOTAL_LISTENERS = " Total PlayerGameInput Listeners: "
    LISTENER_LABEL = " PlayerGameInput Listener: "
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    def __init__(self):
        DownKeyEventHandlerBase._java_defaults(self)
        super(DownKeyEventHandlerBase, self).__init__()
        DownKeyEventHandlerBase._init_fields(self)
    

    def addListener(self, playerGameInput):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        if not (self.list_.contains(playerGameInput)):
            self.list_.add(playerGameInput)
    

    def removeAllListeners(self):
        self.list_.clear()
        java_super_call(super(DownKeyEventHandlerBase, self), "removeAllListeners")
    

    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(DownKeyEventHandlerBase, self), "removeListenerSingleThreaded", eventListenerInterface)
    

    def removeListener(self, eventListenerInterface):
        with self._lock:
            return DownKeyEventHandlerBase.__dict__["_removeListener_unlocked"].__get__(self, DownKeyEventHandlerBase)(eventListenerInterface)

    def _removeListener_unlocked(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(DownKeyEventHandlerBase, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    def fireEventI(self, eventObject):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                playerGameInput = self.list_.objectArray[index]
                playerGameInput.onDownKey(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        index = 0
        eventListenerInterface = None
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.get(index)
                self.processI(eventObject, eventListenerInterface)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
            index += 1
    

    # throws Exception
    def fireEventForGameKeyEvent(self, eventObject):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        size = self.list_.size()
        index = size
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                playerGameInput = self.list_.objectArray[index]
                playerGameInput.onDownKeyEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        index = 0
        eventListenerInterface = None
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.get(index)
                self.processEvent(eventObject, eventListenerInterface)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
            index += 1
    

    # throws Exception
    def processI(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        downKeyEventListenerInterface = eventListenerInterface
        downKeyEventListenerInterface.onDownKey(eventObject)
    

    # throws Exception
    def processEvent(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        downKeyEventListenerInterface = eventListenerInterface
        downKeyEventListenerInterface.onDownKeyEvent(eventObject)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(DownKeyEventHandlerBase, self), "toString"))
        stringBuffer.append(DownKeyEventHandlerBase.TOTAL_LISTENERS)
        stringBuffer.appendint(self.list_.size())
        eventListenerInterface = None
        for index in range(0, self.list_.size()):
            try:
                eventListenerInterface = self.list_.get(index)
                stringBuffer.append(DownKeyEventHandlerBase.LISTENER_LABEL)
                stringBuffer.append(unicode(eventListenerInterface))
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.TOSTRING, e)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.game.input.PlayerGameInput import PlayerGameInput
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


