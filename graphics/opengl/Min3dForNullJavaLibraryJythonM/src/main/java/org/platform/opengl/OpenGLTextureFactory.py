# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.platform.opengl

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory


@java_inherited_overloads
class OpenGLTextureFactory(PlatformTextureBaseFactory):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("gluUtils", None)

    def _init_fields(self):
        self.gluUtils = OpenGLGLUUtils.getInstance()
    

    @staticmethod
    def getInstance():
        return OpenGLTextureFactory.instance
    

    def __init__(self):
        OpenGLTextureFactory._java_defaults(self)
        super(OpenGLTextureFactory, self).__init__()
        OpenGLTextureFactory._init_fields(self)
    

    @java_hints(gl="GL10", target="int", level="int", image="Image", border="int", flip="bool")
    def load(self, gl, target, level, image, border, flip):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Image import Image
        raise RuntimeError()
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Image import Image
from ab.org.platform.opengl.OpenGLGLUUtils import OpenGLGLUUtils


def _OpenGLTextureFactory_instance():
    return OpenGLTextureFactory()

lazy_static(OpenGLTextureFactory, "instance", _OpenGLTextureFactory_instance)

