# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.emulator.swt

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.emulator.swt.SWTProcessor import SWTProcessor


@java_inherited_overloads
class SWTRunnableProcessor(SWTProcessor):
    instanceR = None
    

    @staticmethod
    def getInstance():
        return SWTRunnableProcessor.instanceR
    

    def __init__(self):
        super(SWTRunnableProcessor, self).__init__()
    

    @java_hints(display="Display")
    def process(self, display):
        from ab.org.eclipse.swt.widgets.Display import Display
        self.runnable.run()
# from org.eclipse.swt.widgets.Display import Display


def _SWTRunnableProcessor_instanceR():
    return SWTRunnableProcessor()

lazy_static(SWTRunnableProcessor, "instanceR", _SWTRunnableProcessor_instanceR)

