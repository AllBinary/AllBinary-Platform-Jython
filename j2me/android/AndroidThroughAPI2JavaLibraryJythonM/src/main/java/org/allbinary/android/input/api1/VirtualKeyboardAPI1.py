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
# package org.allbinary.android.input.api1

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.android.input.VirtualKeyboard import VirtualKeyboard
from ab.org.allbinary.input.event.VirtualKeyboardEventListenerInterface import VirtualKeyboardEventListenerInterface


@java_inherited_overloads
class VirtualKeyboardAPI1(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(VirtualKeyboard, VirtualKeyboardEventListenerInterface))
    MIN_API = 1
    MAX_API = 2
    

    @java_hints(activity="Activity")
    def __init__(self, activity):
        from ab.android.app.Activity import Activity
        super(VirtualKeyboardAPI1, self).__init__()
    

    @java_hints(virtualKeyboardEvent="VirtualKeyboardEvent")
    def onVirtualKeyboardEvent(self, virtualKeyboardEvent):
        from ab.org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent
        java_super_call(super(VirtualKeyboardAPI1, self), "onVirtualKeyboardEvent", virtualKeyboardEvent)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        java_super_call(super(VirtualKeyboardAPI1, self), "onEvent", eventObject)
# from android.app.Activity import Activity
# from org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


