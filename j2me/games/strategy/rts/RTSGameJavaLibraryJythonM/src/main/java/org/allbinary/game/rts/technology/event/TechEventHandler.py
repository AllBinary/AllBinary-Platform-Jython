# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.game.rts.technology.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class TechEventHandler(BasicEventHandler):
    eventHandler = None
    

    def __init__(self):
        super(TechEventHandler, self).__init__()
    

    @staticmethod
    def getInstance():
        return TechEventHandler.eventHandler
    

    # throws Exception
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        techEventListenerInterface = (eventListenerInterface)
        techEventListenerInterface.onTechEvent(eventObject)
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


def _TechEventHandler_eventHandler():
    return TechEventHandler()

lazy_static(TechEventHandler, "eventHandler", _TechEventHandler_eventHandler)

