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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.image.opengles.OpenGLESImageTranslate import OpenGLESImageTranslate


@java_inherited_overloads
class OpenGLESDeviceImageTranslate(OpenGLESImageTranslate):
    def _java_defaults(self):
        vars(self).setdefault("translateX", 0.0)
        vars(self).setdefault("translateY", 0.0)
        vars(self).setdefault("translateX2", 0.0)
        vars(self).setdefault("translateY2", 0.0)

    def _init_fields(self):
        self.translateX = 0.0
        self.translateY = 0.0
        self.translateX2 = 0.0
        self.translateY2 = 0.0

    def __init__(self):
        OpenGLESDeviceImageTranslate._java_defaults(self)
        super(OpenGLESDeviceImageTranslate, self).__init__()
        OpenGLESDeviceImageTranslate._init_fields(self)
    

    def translate(self, gl, openGLESImage, x, y):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        openGLESImage.imageProcessor.translate(gl, self.translateX + (openGLESImage.openGLESImageProperties.scaleX * x), self.translateY + (openGLESImage.openGLESImageProperties.scaleY * y))
    

    def translate2(self, gl, openGLESImage):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        openGLESImage.imageProcessor.translate(gl, self.translateX2, self.translateY2)
# from javax.microedition.khronos.opengles.GL10 import GL10


