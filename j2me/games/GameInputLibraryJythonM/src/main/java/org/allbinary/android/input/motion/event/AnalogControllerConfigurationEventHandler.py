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
# package org.allbinary.android.input.motion.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class AnalogControllerConfigurationEventHandler(BasicEventHandler):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return AnalogControllerConfigurationEventHandler.instance
    

    def __init__(self):
        AnalogControllerConfigurationEventHandler._java_defaults(self)
        super(AnalogControllerConfigurationEventHandler, self).__init__()
        AnalogControllerConfigurationEventHandler._init_fields(self)
    

    def addListener(self, analogControllerConfigurationEventListenerInterface):
        if not (self.list_.contains(analogControllerConfigurationEventListenerInterface)):
            self.list_.add(analogControllerConfigurationEventListenerInterface)
    

    def removeAllListeners(self):
        self.list_.clear()
        java_super_call(super(AnalogControllerConfigurationEventHandler, self), "removeAllListeners")
    

    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(AnalogControllerConfigurationEventHandler, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    def fireEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                playerGameInput = self.list_.objectArray[index]
                playerGameInput.onAnalogControllerConfigurationEvent(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        java_super_call(super(AnalogControllerConfigurationEventHandler, self), "fireEvent", eventObject)
    

    # throws Exception
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        analogControllerConfigurationEventListenerInterface = (eventListenerInterface)
        analogControllerConfigurationEventListenerInterface.onAnalogControllerConfigurationEvent(eventObject)
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _AnalogControllerConfigurationEventHandler_instance():
    return AnalogControllerConfigurationEventHandler()

lazy_static(AnalogControllerConfigurationEventHandler, "instance", _AnalogControllerConfigurationEventHandler_instance)

