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
# package org.allbinary.platform.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlatformTextureBaseFactory(object):
    NULL_PLATFORM_TEXTURE_BASE_FACTORY = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        PlatformTextureBaseFactory._init_fields(self)
    

    @java_hints(gl="GL10", target="int", level="int", image="Image", border="int", flip="bool")
    def load(self, gl, target, level, image, border, flip):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Image import Image
        pass
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.string.CommonStrings import CommonStrings


def _PlatformTextureBaseFactory_NULL_PLATFORM_TEXTURE_BASE_FACTORY():
    return PlatformTextureBaseFactory()

lazy_static(PlatformTextureBaseFactory, "NULL_PLATFORM_TEXTURE_BASE_FACTORY", _PlatformTextureBaseFactory_NULL_PLATFORM_TEXTURE_BASE_FACTORY)

