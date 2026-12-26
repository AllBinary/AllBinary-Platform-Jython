# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLFeatureFactory(object):
    instance = None

    def _init_fields(self):
        self.OPENGL_OPTIONS = OpenGLFeature("OpenGL Options")
        self.OPENGL = OpenGLFeature("OpenGL")
        self.OPENGL_SURFACE_VIEW = OpenGLFeature("GLSurfaceView")
        self.OPENGL_2D = OpenGLFeature("OpenGL 2D")
        self.OPENGL_3D = OpenGLFeature("OpenGL 3D")
        self.OPENGL_2D_AND_3D = OpenGLFeature("OpenGL 2D/3D")
        self.OPENGL_AUTO_SELECT = OpenGLFeature("Auto Select")
        self.OPENGL_MINIMUM = OpenGLFeature("Minimum")
        self.OPENGL_AS_GAME_THREAD = OpenGLFeature("As game thread")
        self.OPENGL_AND_GAME_HAVE_DIFFERENT_THREADS = OpenGLFeature("As different threads")
        self.IMAGE_COLOR_DEPTH_4444 = OpenGLFeature("4444")
        self.IMAGE_COLOR_DEPTH_8888 = OpenGLFeature("8888")
        self.IMAGE_COLOR_DEPTH_565 = OpenGLFeature("565")
        self.OPENGL_COLOR_DEPTH_4444 = OpenGLFeature("4444")
        self.OPENGL_COLOR_DEPTH_8888 = OpenGLFeature("8888")
        self.OPENGL_COLOR_DEPTH_565 = OpenGLFeature("565")
        self.OPENGL_DRAW_TEXTURE = OpenGLFeature("GL_OES_draw_texture")
        self.OPENGL_VERTEX_BUFFER_OBJECT = OpenGLFeature("vertex_buffer_object")
        self.OPENGL_SIMPLE_OBJECT3D_PROCESSOR = OpenGLFeature("Simple Object3d Processor")
        self.OPENGL_COMPLEX_OBJECT3D_PROCESSOR = OpenGLFeature("Complex Object3d Processor")
        self.OPENGL_SIMPLE_TEXTURE_PROCESSOR = OpenGLFeature("Simple Texture Processor")
        self.OPENGL_COMPLEX_TEXTURE_PROCESSOR = OpenGLFeature("Complex Texture Processor")
    

    @staticmethod
    def getInstance():
        return OpenGLFeatureFactory.instance
    

    def __init__(self):
        OpenGLFeatureFactory._init_fields(self)
from ab.org.allbinary.graphics.opengles.OpenGLFeature import OpenGLFeature


def _OpenGLFeatureFactory_instance():
    return OpenGLFeatureFactory()

lazy_static(OpenGLFeatureFactory, "instance", _OpenGLFeatureFactory_instance)

