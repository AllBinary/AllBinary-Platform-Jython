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
# package org.allbinary.graphics.font

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor


@java_inherited_overloads
class UpdateMyFontProcessor(MyFontProcessor):
    def _java_defaults(self):
        vars(self).setdefault("updateMeasurementProcessor", None)

    def _init_fields(self):
        if "updateMeasurementProcessor" not in vars(self): self.updateMeasurementProcessor = None
    

    @java_hints(keyValueDrawCharArray="UpdateMyFontInterface")
    def __init__(self, keyValueDrawCharArray):
        UpdateMyFontProcessor._java_defaults(self)
        super(UpdateMyFontProcessor, self).__init__()
        UpdateMyFontProcessor._init_fields(self)
        self.updateMeasurementProcessor = keyValueDrawCharArray
    

    @java_hints(graphics="Graphics")
    def process(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.updateMeasurementProcessor.updateMeasurement(graphics)
# from javax.microedition.lcdui.Graphics import Graphics


