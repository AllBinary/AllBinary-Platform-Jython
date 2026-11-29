# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class RawKeyEventHandler(object):
    instance = None
    TOTAL_LISTENERS = "Total Listeners: "
    LISTENER_LABEL = " Listener: "

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "eventListenerInterfaceList" not in vars(self): self.eventListenerInterfaceList = None
    

    @staticmethod
    def getInstance():
        return RawKeyEventHandler.instance
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        RawKeyEventHandler._init_fields(self)
        self.eventListenerInterfaceList = BasicArrayListD()
    

    def removeAllListeners(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.eventListenerInterfaceList = BasicArrayListD()
    

    def addListeners(self, vector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        eventListenerInterface = None
        size = vector.size()
        for index in range(0, size):
            eventListenerInterface = vector.get(index)
            self.addListener(eventListenerInterface)
    

    def addListenerSingleThreaded(self, eventListenerInterface):
        if not (self.eventListenerInterfaceList.contains(eventListenerInterface)):
            self.eventListenerInterfaceList.add(eventListenerInterface)
    

    def addListener(self, eventListenerInterface):
        if not (self.eventListenerInterfaceList.contains(eventListenerInterface)):
            self.eventListenerInterfaceList.add(eventListenerInterface)
    

    def removeListenerSingleThreaded(self, eventListenerInterface):
        self.eventListenerInterfaceList.remove(eventListenerInterface)
    

    def removeListener(self, eventListenerInterface):
        self.eventListenerInterfaceList.remove(eventListenerInterface)
    

    # throws Exception
    def fireEvent(self, keyCode, deviceId, repeated):
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        eventListenerInterface = None
        index = 0
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.get(index)
                self.process(keyCode, deviceId, repeated, eventListenerInterface)
            except Exception as e:
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
            index += 1
    

    # throws Exception
    def process(self, keyCode, deviceId, repeated, eventListenerInterface):
        eventListenerInterface.onEventRaw(keyCode, deviceId, repeated)
    

    def getEventListenerInterfaceListP(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.eventListenerInterfaceList
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        stringBuffer = StringMaker()
        stringBuffer.append(RawKeyEventHandler.TOTAL_LISTENERS)
        stringBuffer.appendint(self.eventListenerInterfaceList.size())
        eventListenerInterface = None
        index = 0
        while index < self.eventListenerInterfaceList.size():
            try:
                eventListenerInterface = self.eventListenerInterfaceList.get(index)
                stringBuffer.append(RawKeyEventHandler.LISTENER_LABEL)
                stringBuffer.append(unicode(eventListenerInterface))
            except Exception as e:
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.TOSTRING, e)
            index += 1
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _RawKeyEventHandler_instance():
    return RawKeyEventHandler()

lazy_static(RawKeyEventHandler, "instance", _RawKeyEventHandler_instance)

