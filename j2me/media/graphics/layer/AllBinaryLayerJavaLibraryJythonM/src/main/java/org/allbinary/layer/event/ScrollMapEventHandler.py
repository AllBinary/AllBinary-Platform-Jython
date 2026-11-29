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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class ScrollMapEventHandler(BasicEventHandler):
    SINGLETON = None
    

    def __init__(self):
        super(ScrollMapEventHandler, self).__init__()
    

    @staticmethod
    def getInstance():
        return ScrollMapEventHandler.SINGLETON
    

    # throws Exception
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        scrollMapEventListenerInterface = (eventListenerInterface)
        scrollMapEventListenerInterface.onMoveEvent(eventObject)
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


def _ScrollMapEventHandler_SINGLETON():
    return ScrollMapEventHandler()

lazy_static(ScrollMapEventHandler, "SINGLETON", _ScrollMapEventHandler_SINGLETON)

