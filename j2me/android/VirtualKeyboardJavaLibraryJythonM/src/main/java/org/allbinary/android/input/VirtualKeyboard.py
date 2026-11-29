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
# package org.allbinary.android.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class VirtualKeyboard(object):
    NULL_VIRTUAL_KEYBOARD = None
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    def onVirtualKeyboardEvent(self, virtualKeyboardEvent):
        from ab.org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent
        pass
    

    def forceHide(self):
        pass
    

    def hide(self):
        pass
# from org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings


def _VirtualKeyboard_NULL_VIRTUAL_KEYBOARD():
    return VirtualKeyboard()

lazy_static(VirtualKeyboard, "NULL_VIRTUAL_KEYBOARD", _VirtualKeyboard_NULL_VIRTUAL_KEYBOARD)

