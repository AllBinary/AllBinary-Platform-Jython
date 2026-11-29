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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ScreenListenerHandler(object):
    instance = None

    def _init_fields(self):
        self.screenListenerInterface = ScreenEmptyListener()

    def __init__(self):
        ScreenListenerHandler._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ScreenListenerHandler.instance
    

    def setListener(self, screenListenerInterface):
        self.screenListenerInterface = screenListenerInterface
    

    def fireWithState(self, isFullScreen):
        self.screenListenerInterface.onFullScreen(isFullScreen)
    

    def fire(self):
        self.screenListenerInterface.onFullScreenDisplay()
from ab.org.allbinary.graphics.ScreenEmptyListener import ScreenEmptyListener


def _ScreenListenerHandler_instance():
    return ScreenListenerHandler()

lazy_static(ScreenListenerHandler, "instance", _ScreenListenerHandler_instance)

