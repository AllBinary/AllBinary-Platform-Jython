# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.platform.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.image.opengles.OpenGLImageUtilBase import OpenGLImageUtilBase


@java_inherited_overloads
class OpenGLImageUtil(OpenGLImageUtilBase):
    instance = None

    def __init__(self):
        super(OpenGLImageUtil, self).__init__()
    

    @staticmethod
    def getInstance():
        return OpenGLImageUtil.instance


def _OpenGLImageUtil_instance():
    return OpenGLImageUtil()

lazy_static(OpenGLImageUtil, "instance", _OpenGLImageUtil_instance)

