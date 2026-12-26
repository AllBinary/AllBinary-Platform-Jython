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
# package org.allbinary.android.input.api3

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.android.input.VirtualKeyboard import VirtualKeyboard
from ab.org.allbinary.input.event.VirtualKeyboardEventListenerInterface import VirtualKeyboardEventListenerInterface


@java_inherited_overloads
class VirtualKeyboardAPI3(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(VirtualKeyboard, VirtualKeyboardEventListenerInterface))
    MAX_API = 2147483647
    MIN_API = 3
    def _java_defaults(self):
        vars(self).setdefault("virtualKeyboard", False)
        vars(self).setdefault("activity", None)
        vars(self).setdefault("showVirtualKeyboardRunnable", None)
        vars(self).setdefault("hideVirtualKeyboardRunnable", None)

    def _init_fields(self):
        if "virtualKeyboard" not in vars(self): self.virtualKeyboard = False
        if "activity" not in vars(self): self.activity = None
        if "showVirtualKeyboardRunnable" not in vars(self): self.showVirtualKeyboardRunnable = None
        if "hideVirtualKeyboardRunnable" not in vars(self): self.hideVirtualKeyboardRunnable = None
    

    @java_hints(activity="Activity")
    def __init__(self, activity):
        VirtualKeyboardAPI3._java_defaults(self)
        from ab.org.allbinary.android.input.api3.ShowVirtualKeyboardRunnable import ShowVirtualKeyboardRunnable
        from ab.org.allbinary.android.input.api3.HideVirtualKeyboardRunnable import HideVirtualKeyboardRunnable
        from ab.android.app.Activity import Activity
        from ab.org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
        super(VirtualKeyboardAPI3, self).__init__()
        VirtualKeyboardAPI3._init_fields(self)
        self.activity = activity
        self.showVirtualKeyboardRunnable = ShowVirtualKeyboardRunnable(self.activity)
        self.hideVirtualKeyboardRunnable = HideVirtualKeyboardRunnable(self.activity)
        virtualKeyboardEventHandler = VirtualKeyboardEventHandler.getInstance()
        virtualKeyboardEventHandler.removeAllListeners()
        virtualKeyboardEventHandler.addListenerInterface(self)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(virtualKeyboardEvent="VirtualKeyboardEvent")
    def onVirtualKeyboardEvent(self, virtualKeyboardEvent):
        from ab.org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent
        isShow = virtualKeyboardEvent.getSource()
        if isShow:
            self.showVirtualKeyboard()
        else:
            self.hideVirtualKeyboard()
    

    def forceHide(self):
        self.hideVirtualKeyboard()
    

    def hide(self):
        if self.virtualKeyboard:
            self.forceHide()
    

    def showVirtualKeyboard(self):
        self.activity.runOnUiThread(self.showVirtualKeyboardRunnable)
        self.virtualKeyboard = True
    

    def hideVirtualKeyboard(self):
        self.activity.runOnUiThread(self.hideVirtualKeyboardRunnable)
        self.virtualKeyboard = False
# from android.app.Activity import Activity
# from org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent
# from org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings


