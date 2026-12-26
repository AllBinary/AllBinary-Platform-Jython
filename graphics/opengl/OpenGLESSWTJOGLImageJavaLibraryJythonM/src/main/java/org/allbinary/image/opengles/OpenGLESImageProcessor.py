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
# package org.allbinary.image.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLESImageProcessor(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLESImageProcessor.instance
    

    @java_hints(gl="GL10", translateX="float", translateY="float")
    def translate(self, gl, translateX, translateY):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        gl.glTranslatef(translateX, translateY, 0)
    

    @java_hints(gl="GL10", angle="float")
    def rotate(self, gl, angle):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        gl.glRotatef(-angle, 0, 0, 1)
    

    @java_hints(gl="GL10", scaleX="float", scaleY="float")
    def scale(self, gl, scaleX, scaleY):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        gl.glScalef(scaleX, scaleY, 1)
    

    @java_hints(gl="GL10", red="float", green="float", blue="float", alpha="float")
    def colorMask(self, gl, red, green, blue, alpha):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.opengles.GL10 import GL10


def _OpenGLESImageProcessor_instance():
    return OpenGLESImageProcessor()

lazy_static(OpenGLESImageProcessor, "instance", _OpenGLESImageProcessor_instance)

