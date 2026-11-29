# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLThreadUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLThreadUtil.instance
    

    def set(self, glSurfaceView):
        pass
    

    def onPause(self):
        pass
    

    def onResume(self):
        pass


def _OpenGLThreadUtil_instance():
    return OpenGLThreadUtil()

lazy_static(OpenGLThreadUtil, "instance", _OpenGLThreadUtil_instance)

