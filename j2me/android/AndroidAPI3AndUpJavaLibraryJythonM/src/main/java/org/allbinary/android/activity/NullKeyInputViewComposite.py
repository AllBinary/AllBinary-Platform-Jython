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
# package org.allbinary.android.activity

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.activity.KeyInputViewCompositeInterface import KeyInputViewCompositeInterface


class NullKeyInputViewComposite(KeyInputViewCompositeInterface):
    NULL_KEY_INPUT_VIEW_COMPOSITE = None
    

    @java_hints(keyInputView="View")
    def setKeyInputView(self, keyInputView):
        from ab.android.view.View import View
        pass
    

    def getRootView(self):
        from ab.android.view.View import View
        raise RuntimeError()
    

    def getView(self):
        from ab.android.view.View import View
        raise RuntimeError()
    

    @java_hints(action="object")
    def runOnUiThread(self, action):
        pass
# from android.view.View import View


def _NullKeyInputViewComposite_NULL_KEY_INPUT_VIEW_COMPOSITE():
    return NullKeyInputViewComposite()

lazy_static(NullKeyInputViewComposite, "NULL_KEY_INPUT_VIEW_COMPOSITE", _NullKeyInputViewComposite_NULL_KEY_INPUT_VIEW_COMPOSITE)

