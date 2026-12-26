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
# package org.allbinary.image.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLESImageTranslate(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLESImageTranslate.instance
    

    @java_hints(gl="GL10", openGLESImage="OpenGLESImage", x="float", y="float")
    def translate(self, gl, openGLESImage, x, y):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        openGLESImage.imageProcessor.translate(gl, x, y)
    

    @java_hints(gl="GL10", openGLESImage="OpenGLESImage")
    def translate2(self, gl, openGLESImage):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.opengles.GL10 import GL10


def _OpenGLESImageTranslate_instance():
    return OpenGLESImageTranslate()

lazy_static(OpenGLESImageTranslate, "instance", _OpenGLESImageTranslate_instance)

