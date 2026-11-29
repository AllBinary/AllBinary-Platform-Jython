# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.image.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLStrings(object):
    instance = None

    def _init_fields(self):
        self.GL_ERROR_LABEL = "GLError: "
        self.SET = "set(GL10)"

    def __init__(self):
        OpenGLStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OpenGLStrings.instance


def _OpenGLStrings_instance():
    return OpenGLStrings()

lazy_static(OpenGLStrings, "instance", _OpenGLStrings_instance)

