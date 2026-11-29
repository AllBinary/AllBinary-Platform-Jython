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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLESImageProcessor(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLESImageProcessor.instance
    

    def translate(self, gl, translateX, translateY):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        gl.glTranslatef(translateX, translateY, 0)
    

    def rotate(self, gl, angle):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        gl.glRotatef(-angle, 0, 0, 1)
    

    def scale(self, gl, scaleX, scaleY):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        gl.glScalef(scaleX, scaleY, 1)
    

    def colorMask(self, gl, red, green, blue, alpha):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.opengles.GL10 import GL10


def _OpenGLESImageProcessor_instance():
    return OpenGLESImageProcessor()

lazy_static(OpenGLESImageProcessor, "instance", _OpenGLESImageProcessor_instance)

