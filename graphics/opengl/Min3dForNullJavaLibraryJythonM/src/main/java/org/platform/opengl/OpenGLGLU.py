# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.platform.opengl

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLGLU(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLGLU.instance
    

    def gluLookAt(self, gl, eyeX, eyeY, eyeZ, centerX, centerY, centerZ, upX, upY, upZ):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    def gluProject(self, gl, objX, objY, objZ, model, modelOffset, project, projectOffset, view, viewOffset, win, winOffset):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    def gluUnProject(self, gl, winX, winY, winZ, model, modelOffset, project, projectOffset, view, viewOffset, obj, objOffset):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    def glFrustumf(self, gl, lt, rt, btm, top, zNear, zFar):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
# from javax.microedition.khronos.opengles.GL10 import GL10


def _OpenGLGLU_instance():
    return OpenGLGLU()

lazy_static(OpenGLGLU, "instance", _OpenGLGLU_instance)

