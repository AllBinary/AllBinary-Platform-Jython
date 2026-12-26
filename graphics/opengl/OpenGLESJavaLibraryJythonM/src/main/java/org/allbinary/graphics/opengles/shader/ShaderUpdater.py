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


class ShaderUpdater(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.opengles.renderer.RendererStrings import RendererStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.rendererStrings = RendererStrings.getInstance()

    def __init__(self):
        ShaderUpdater._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ShaderUpdater.instance
    

    @java_hints(gl="GL10", eglConfig="EGLConfig")
    def onSurfaceCreated(self, gl, eglConfig):
        from ab.javax.microedition.khronos.egl.EGLConfig import EGLConfig
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.egl.EGLConfig import EGLConfig
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.graphics.opengles.renderer.RendererStrings import RendererStrings
# from org.allbinary.string.CommonStrings import CommonStrings


def _ShaderUpdater_instance():
    return ShaderUpdater()

lazy_static(ShaderUpdater, "instance", _ShaderUpdater_instance)

