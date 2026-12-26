# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.platform.opengl

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLGLU(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLGLU.instance
    

    @java_hints(gl="GL10", eyeX="float", eyeY="float", eyeZ="float", centerX="float", centerY="float", centerZ="float", upX="float", upY="float", upZ="float")
    def gluLookAt(self, gl, eyeX, eyeY, eyeZ, centerX, centerY, centerZ, upX, upY, upZ):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    @java_hints(gl="GL10", objX="float", objY="float", objZ="float", model="list[float]", modelOffset="int", project="list[float]", projectOffset="int", view="list[int]", viewOffset="int", win="list[float]", winOffset="int")
    def gluProject(self, gl, objX, objY, objZ, model, modelOffset, project, projectOffset, view, viewOffset, win, winOffset):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    @java_hints(gl="GL10", winX="float", winY="float", winZ="float", model="list[float]", modelOffset="int", project="list[float]", projectOffset="int", view="list[int]", viewOffset="int", obj="list[float]", objOffset="int")
    def gluUnProject(self, gl, winX, winY, winZ, model, modelOffset, project, projectOffset, view, viewOffset, obj, objOffset):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    @java_hints(gl="GL10", lt="float", rt="float", btm="float", top="float", zNear="float", zFar="float")
    def glFrustumf(self, gl, lt, rt, btm, top, zNear, zFar):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
# from javax.microedition.khronos.opengles.GL10 import GL10


def _OpenGLGLU_instance():
    return OpenGLGLU()

lazy_static(OpenGLGLU, "instance", _OpenGLGLU_instance)

