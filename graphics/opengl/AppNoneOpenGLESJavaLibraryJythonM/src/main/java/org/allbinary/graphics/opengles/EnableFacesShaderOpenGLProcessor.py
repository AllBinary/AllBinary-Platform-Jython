# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.threed.min3d.renderer.processor.ObjectThreedOpenGLProcessor import ObjectThreedOpenGLProcessor


@java_inherited_overloads
class EnableFacesShaderOpenGLProcessor(ObjectThreedOpenGLProcessor):
    instance = None
    

    @staticmethod
    def getInstance():
        return EnableFacesShaderOpenGLProcessor.instance
    

    def __init__(self):
        super(EnableFacesShaderOpenGLProcessor, self).__init__()
    

    def process(self, gl, anyType):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.opengles.GL10 import GL10


def _EnableFacesShaderOpenGLProcessor_instance():
    return EnableFacesShaderOpenGLProcessor()

lazy_static(EnableFacesShaderOpenGLProcessor, "instance", _EnableFacesShaderOpenGLProcessor_instance)

