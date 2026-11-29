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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLESImageTranslate(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLESImageTranslate.instance
    

    def translate(self, gl, openGLESImage, x, y):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        openGLESImage.imageProcessor.translate(gl, x, y)
    

    def translate2(self, gl, openGLESImage):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.opengles.GL10 import GL10


def _OpenGLESImageTranslate_instance():
    return OpenGLESImageTranslate()

lazy_static(OpenGLESImageTranslate, "instance", _OpenGLESImageTranslate_instance)

