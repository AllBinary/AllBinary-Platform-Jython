# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.view

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.view.EmulatorViewInterface import EmulatorViewInterface


class NullEmulatorView(EmulatorViewInterface):
    NULL_EMULATOR_VIEW = None
    

    def setMidlet(self, midlet):
        from ab.javax.microedition.midlet.MIDlet import MIDlet
        pass
    

    def onEmulatorInitComplete(self, midletActivity):
        pass
    

    def onSetDisplayable(self, displayable):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        pass
# from javax.microedition.lcdui.Displayable import Displayable
# from javax.microedition.midlet.MIDlet import MIDlet


def _NullEmulatorView_NULL_EMULATOR_VIEW():
    return NullEmulatorView()

lazy_static(NullEmulatorView, "NULL_EMULATOR_VIEW", _NullEmulatorView_NULL_EMULATOR_VIEW)

