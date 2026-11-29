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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ResizableListenerHandler(object):
    instance = None
    _lock = threading.RLock()
    

    @staticmethod
    def getInstance():
        return ResizableListenerHandler.instance
    

    def setListener(self, resizableListenerInterface):
        pass
    

    def fire(self, isFullScreen):
        pass
    

    # throws Exception
    def fireEvent(self, value):
        with self._lock:
            return ResizableListenerHandler.__dict__["_fireEvent_unlocked"].__get__(self, ResizableListenerHandler)(value)

    def _fireEvent_unlocked(self, value):
        pass


def _ResizableListenerHandler_instance():
    return ResizableListenerHandler()

lazy_static(ResizableListenerHandler, "instance", _ResizableListenerHandler_instance)

