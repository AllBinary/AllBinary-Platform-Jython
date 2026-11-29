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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.image.opengles.OpenGLESImageProcessor import OpenGLESImageProcessor


@java_inherited_overloads
class ModifierOpenGLESImageProcessor(OpenGLESImageProcessor):
    instanceC = None

    def __init__(self):
        super(ModifierOpenGLESImageProcessor, self).__init__()
    

    @staticmethod
    def getInstance():
        return ModifierOpenGLESImageProcessor.instanceC
    

    def colorMask(self, gl, red, green, blue, alpha):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        gl.glColor4f(red, green, blue, alpha)
# from javax.microedition.khronos.opengles.GL10 import GL10


def _ModifierOpenGLESImageProcessor_instanceC():
    return ModifierOpenGLESImageProcessor()

lazy_static(ModifierOpenGLESImageProcessor, "instanceC", _ModifierOpenGLESImageProcessor_instanceC)

