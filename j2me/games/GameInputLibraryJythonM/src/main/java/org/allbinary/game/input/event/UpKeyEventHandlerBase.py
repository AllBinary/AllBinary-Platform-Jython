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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class UpKeyEventHandlerBase(BasicEventHandler):
    TOTAL_LISTENERS = " Total PlayerGameInput Listeners: "
    LISTENER_LABEL = " PlayerGameInput Listener: "
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    def __init__(self):
        UpKeyEventHandlerBase._java_defaults(self)
        super(UpKeyEventHandlerBase, self).__init__()
        UpKeyEventHandlerBase._init_fields(self)
    

    @java_hints(playerGameInput="PlayerGameInput")
    def addListener(self, playerGameInput):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        if not (self.list_.contains(playerGameInput)):
            self.list_.add(playerGameInput)
    

    def removeAllListeners(self):
        self.list_.clear()
        java_super_call(super(UpKeyEventHandlerBase, self), "removeAllListeners")
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListenerSingleThreaded(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(UpKeyEventHandlerBase, self), "removeListenerSingleThreaded", eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        with java_monitor(self.lockObject):
            self.list_.remove(eventListenerInterface)
            java_super_call(super(UpKeyEventHandlerBase, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    @java_hints(eventObject="int")
    def fireEventForInteger(self, eventObject):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            try:
                playerGameInput = self.list_.objectArray[index]
                playerGameInput.onUpKeyEvent(eventObject)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        index = 0
        eventListenerInterface = None
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.get(index)
                self.processForInteger(eventObject, eventListenerInterface)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
            index = index + 1 if index != 2147483647 else -2147483648
    

    # throws Exception
    @java_hints(eventObject="int", eventListenerInterface="EventListenerInterface")
    def processForInteger(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        upKeyEventListenerInterface = eventListenerInterface
        upKeyEventListenerInterface.onUpKeyEvent(eventObject)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(UpKeyEventHandlerBase, self), "toString"))
        stringBuffer.append(UpKeyEventHandlerBase.TOTAL_LISTENERS)
        stringBuffer.appendint(self.list_.size())
        index = 0
        while index < self.list_.size():
            try:
                eventListenerInterface = self.list_.get(index)
                stringBuffer.append(UpKeyEventHandlerBase.LISTENER_LABEL)
                stringBuffer.append(unicode(eventListenerInterface))
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.TOSTRING, e)
            index += 1
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.game.input.PlayerGameInput import PlayerGameInput
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


