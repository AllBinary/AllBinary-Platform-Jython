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
# package org.allbinary.graphics.opengles.vbo

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.threed.min3d.renderer.processor.ObjectThreedOpenGLProcessor import ObjectThreedOpenGLProcessor


@java_inherited_overloads
class TextureAttributePointerVBOOpenGLProcessor(ObjectThreedOpenGLProcessor):
    instance = None
    

    @staticmethod
    def getInstance():
        return TextureAttributePointerVBOOpenGLProcessor.instance
    

    def __init__(self):
        super(TextureAttributePointerVBOOpenGLProcessor, self).__init__()
    

    @java_hints(gl="GL10", anyType="object")
    def process(self, gl, anyType):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
# from javax.microedition.khronos.opengles.GL10 import GL10


def _TextureAttributePointerVBOOpenGLProcessor_instance():
    return TextureAttributePointerVBOOpenGLProcessor()

lazy_static(TextureAttributePointerVBOOpenGLProcessor, "instance", _TextureAttributePointerVBOOpenGLProcessor_instance)

