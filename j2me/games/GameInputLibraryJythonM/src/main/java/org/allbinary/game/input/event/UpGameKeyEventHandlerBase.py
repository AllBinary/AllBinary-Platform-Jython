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
class UpGameKeyEventHandlerBase(BasicEventHandler):
    TOTAL_LISTENERS = " Total PlayerGameInput Listeners: "
    LISTENER_LABEL = " PlayerGameInput Listener: "
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    def __init__(self):
        UpGameKeyEventHandlerBase._java_defaults(self)
        super(UpGameKeyEventHandlerBase, self).__init__()
        UpGameKeyEventHandlerBase._init_fields(self)
    

    def addListener(self, playerGameInput):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        if not (self.list_.contains(playerGameInput)):
            self.list_.add(playerGameInput)
    

    def removeAllListeners(self):
        self.list_.clear()
        java_super_call(super(UpGameKeyEventHandlerBase, self), "removeAllListeners")
    

    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(UpGameKeyEventHandlerBase, self), "removeListenerSingleThreaded", eventListenerInterface)
    

    def removeListener(self, eventListenerInterface):
        with self._lock:
            return UpGameKeyEventHandlerBase.__dict__["_removeListener_unlocked"].__get__(self, UpGameKeyEventHandlerBase)(eventListenerInterface)

    def _removeListener_unlocked(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(UpGameKeyEventHandlerBase, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    def fireEvent(self, eventObject):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                playerGameInput = self.list_.objectArray[index]
                playerGameInput.onUpGameKeyEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        java_super_call(super(UpGameKeyEventHandlerBase, self), "fireEvent", eventObject)
    

    # throws Exception
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        upGameKeyEventListenerInterface = eventListenerInterface
        upGameKeyEventListenerInterface.onUpGameKeyEvent(eventObject)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        stringBuffer = StringMaker()
        size = self.list_.size()
        stringBuffer.append(java_super_call(super(UpGameKeyEventHandlerBase, self), "toString"))
        stringBuffer.append(UpGameKeyEventHandlerBase.TOTAL_LISTENERS)
        stringBuffer.appendint(size)
        for index in range(0, size):
            try:
                eventListenerInterface = self.list_.get(index)
                stringBuffer.append(UpGameKeyEventHandlerBase.LISTENER_LABEL)
                stringBuffer.append(unicode(eventListenerInterface))
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.TOSTRING, e)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.game.input.PlayerGameInput import PlayerGameInput
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


