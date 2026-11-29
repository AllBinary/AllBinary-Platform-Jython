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
# package org.allbinary.graphics.color

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class ColorChangeEventHandler(BasicEventHandler):
    eventHandler = None
    _lock = threading.RLock()
    

    def __init__(self):
        super(ColorChangeEventHandler, self).__init__()
    

    @staticmethod
    def getInstance():
        with ColorChangeEventHandler._lock:
            return ColorChangeEventHandler._getInstance_unlocked()

    @staticmethod
    def _getInstance_unlocked():
        return ColorChangeEventHandler.eventHandler


def _ColorChangeEventHandler_eventHandler():
    return ColorChangeEventHandler()

lazy_static(ColorChangeEventHandler, "eventHandler", _ColorChangeEventHandler_eventHandler)

