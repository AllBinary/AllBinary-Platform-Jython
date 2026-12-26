# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2009 AllBinary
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
# package org.allbinary.android.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class GameInputMotionInfo(object):

    def _init_fields(self):
        if "MAX_API" not in vars(self): self.MAX_API = 0
        if "MAX_POINTERS" not in vars(self): self.MAX_POINTERS = 0
    

    @java_hints(maxApi="int", maxPointers="int")
    def __init__(self, maxApi, maxPointers):
        GameInputMotionInfo._init_fields(self)
        self.MAX_API = maxApi
        self.MAX_POINTERS = maxPointers


