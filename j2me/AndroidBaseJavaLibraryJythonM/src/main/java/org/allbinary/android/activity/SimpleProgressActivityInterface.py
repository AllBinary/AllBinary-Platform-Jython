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
# package org.allbinary.android.activity

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class SimpleProgressActivityInterface(object):
    

    @java_hints(action="object")
    def runOnUiThread(self, action):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="int", text="str")
    def onSetProgress(self, value, text):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(animationSequence="list[int]")
    def onDismissProgress(self, animationSequence):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(indeterminate="bool", animationSequence="list[int]")
    def onShowProgress(self, indeterminate, animationSequence):
        raise NotImplementedError()


