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
# package org.allbinary.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class AllMotionRecognizer(object):
    index = 0

    def _init_fields(self):
        if "id" not in vars(self): self.id = 0
    

    def __init__(self):
        AllMotionRecognizer._init_fields(self)
        self.id = (setattr(AllMotionRecognizer, "index", _jo1 + 1 if [_jo1 for _jo1 in (AllMotionRecognizer.index,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int", modifiers="int")
    def processStartMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int", modifiers="int")
    def processEndMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int", modifiers="int")
    def processDraggedMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int", modifiers="int")
    def processMovedMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int", modifiers="int")
    def processScrolledMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    def getId(self):
        return self.id


