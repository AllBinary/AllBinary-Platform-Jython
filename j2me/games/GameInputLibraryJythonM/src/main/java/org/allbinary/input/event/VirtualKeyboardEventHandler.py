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
# package org.allbinary.input.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class VirtualKeyboardEventHandler(BasicEventHandler):
    gameKeyEventHandler = None
    def _java_defaults(self):
        vars(self).setdefault("SHOW_EVENT", None)
        vars(self).setdefault("HIDE_EVENT", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        self.SHOW_EVENT = VirtualKeyboardEvent(BooleanFactory.getInstance().TRUE)
        self.HIDE_EVENT = VirtualKeyboardEvent(BooleanFactory.getInstance().FALSE)
    

    def __init__(self):
        VirtualKeyboardEventHandler._java_defaults(self)
        super(VirtualKeyboardEventHandler, self).__init__()
        VirtualKeyboardEventHandler._init_fields(self)
    

    @staticmethod
    def getInstance():
        return VirtualKeyboardEventHandler.gameKeyEventHandler
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject", eventListenerInterface="EventListenerInterface")
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        virtualKeyboardEventListenerInterface = eventListenerInterface
        virtualKeyboardEventListenerInterface.onVirtualKeyboardEvent(eventObject)
    

    def open(self):
        try:
            time.sleep((120) / 1000)
            self.fireEvent(self.SHOW_EVENT)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "open", e)
    

    # throws Exception
    def close(self):
        try:
            time.sleep((120) / 1000)
            self.fireEvent(self.HIDE_EVENT)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CLOSE, e)
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
from ab.org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent


def _VirtualKeyboardEventHandler_gameKeyEventHandler():
    return VirtualKeyboardEventHandler()

lazy_static(VirtualKeyboardEventHandler, "gameKeyEventHandler", _VirtualKeyboardEventHandler_gameKeyEventHandler)

