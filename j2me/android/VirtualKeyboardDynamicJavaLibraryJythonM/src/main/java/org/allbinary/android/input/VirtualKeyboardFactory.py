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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class VirtualKeyboardFactory(object):
    virtualKeyboard = None
    

    @staticmethod
    @java_hints(activity="Activity")
    def init(activity):
        from ab.org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
        from ab.org.allbinary.android.input.api1.VirtualKeyboardAPI1 import VirtualKeyboardAPI1
        from ab.org.allbinary.android.input.api3.VirtualKeyboardAPI3 import VirtualKeyboardAPI3
        from ab.android.app.Activity import Activity
        SDK_VERSION = AndroidInfoFactory.getInstance().getVersion()
        if SDK_VERSION <= 2:
            VirtualKeyboardFactory.virtualKeyboard = VirtualKeyboardAPI1(activity)
        else:
            VirtualKeyboardFactory.virtualKeyboard = VirtualKeyboardAPI3(activity)
    

    @staticmethod
    def getInstance():
        return VirtualKeyboardFactory.virtualKeyboard
# from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
# from org.allbinary.android.input.api1.VirtualKeyboardAPI1 import VirtualKeyboardAPI1
# from org.allbinary.android.input.api3.VirtualKeyboardAPI3 import VirtualKeyboardAPI3
# from android.app.Activity import Activity


def _VirtualKeyboardFactory_virtualKeyboard():
    from ab.org.allbinary.android.input.VirtualKeyboard import VirtualKeyboard
    return VirtualKeyboard.NULL_VIRTUAL_KEYBOARD

lazy_static(VirtualKeyboardFactory, "virtualKeyboard", _VirtualKeyboardFactory_virtualKeyboard)

