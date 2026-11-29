# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLUtil.instance
    

    def addImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        return image
    

    def clear(self):
        pass
    

    def addRunnable(self, runnable):
        pass
# from javax.microedition.lcdui.Image import Image


def _OpenGLUtil_instance():
    return OpenGLUtil()

lazy_static(OpenGLUtil, "instance", _OpenGLUtil_instance)

