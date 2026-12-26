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
# package min3d.core

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class Renderer(object):
    

    @java_hints(gl="GL10", config="EGLConfig")
    def onSurfaceCreated(self, gl, config):
        from ab.javax.microedition.khronos.egl.EGLConfig import EGLConfig
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise NotImplementedError()
    

    @java_hints(gl="GL10", width="int", height="int")
    def onSurfaceChanged(self, gl, width, height):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise NotImplementedError()
    

    @java_hints(gl="GL10")
    def onDrawFrame(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise NotImplementedError()
# from javax.microedition.khronos.egl.EGLConfig import EGLConfig
# from javax.microedition.khronos.opengles.GL10 import GL10


