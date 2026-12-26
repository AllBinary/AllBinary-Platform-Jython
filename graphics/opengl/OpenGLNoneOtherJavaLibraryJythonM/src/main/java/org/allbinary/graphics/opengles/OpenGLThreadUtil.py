# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLThreadUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLThreadUtil.instance
    

    @java_hints(glSurfaceView="object")
    def set(self, glSurfaceView):
        pass
    

    def onPause(self):
        pass
    

    def onResume(self):
        pass


def _OpenGLThreadUtil_instance():
    return OpenGLThreadUtil()

lazy_static(OpenGLThreadUtil, "instance", _OpenGLThreadUtil_instance)

