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
# package org.allbinary.graphics.opengles.shader

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ShaderInitializer(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        ShaderInitializer._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ShaderInitializer.instance
    

    @java_hints(gl="GL10", shader="list[Shader]", attributeArray="list[str]")
    def init(self, gl, shader, attributeArray):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        return -1
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.string.CommonStrings import CommonStrings


def _ShaderInitializer_instance():
    return ShaderInitializer()

lazy_static(ShaderInitializer, "instance", _ShaderInitializer_instance)

