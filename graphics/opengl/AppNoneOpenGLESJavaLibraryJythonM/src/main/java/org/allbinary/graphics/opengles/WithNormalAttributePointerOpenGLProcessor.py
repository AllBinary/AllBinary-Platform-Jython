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
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.threed.min3d.renderer.processor.ObjectThreedOpenGLProcessor import ObjectThreedOpenGLProcessor


@java_inherited_overloads
class WithNormalAttributePointerOpenGLProcessor(ObjectThreedOpenGLProcessor):
    instance = None
    

    @staticmethod
    def getInstance():
        return WithNormalAttributePointerOpenGLProcessor.instance
    

    def __init__(self):
        super(WithNormalAttributePointerOpenGLProcessor, self).__init__()
    

    def process(self, gl, aObject3d):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
# from javax.microedition.khronos.opengles.GL10 import GL10


def _WithNormalAttributePointerOpenGLProcessor_instance():
    return WithNormalAttributePointerOpenGLProcessor()

lazy_static(WithNormalAttributePointerOpenGLProcessor, "instance", _WithNormalAttributePointerOpenGLProcessor_instance)

