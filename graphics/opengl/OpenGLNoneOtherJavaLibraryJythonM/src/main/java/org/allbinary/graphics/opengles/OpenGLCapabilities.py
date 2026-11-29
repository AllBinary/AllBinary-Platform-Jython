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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLCapabilities(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.CUSTOM_GL_SURFACE_VIEW = True
        self.VERSION_1_0 = "1.0"
        self.VERSION_1_1 = "1.1"
        self.VERSION_2_0 = "2.0"
        self.VERSION_3_0 = "3.0"
        self.VERSION_3_1 = "3.1"
        self.VERSION_3_2 = "3.2"
        self.VERSION_HIGHER_THAN_EXISTS = "999.999"
        self.glVersion = StringUtil.getInstance().EMPTY_STRING
        self.shaderVersion = 0
        self.glInstanceVersion = StringUtil.getInstance().EMPTY_STRING
        self.maxTextureSize = 64
    

    @staticmethod
    def getInstance():
        return OpenGLCapabilities.instance
    

    def __init__(self):
        OpenGLCapabilities._init_fields(self)
    

    def isInitialized(self):
        return True
    

    def initCapabilities(self, gl):
        pass
    

    def isGlExtensionDrawTexture(self):
        return False
    

    def getGlVersion(self):
        return self.glVersion
    

    def isVertexBufferObjectSupport(self):
        return False
    

    def isTextureSizeValid(self, widthAndHeight):
        return True
# from org.allbinary.logic.string.StringUtil import StringUtil


def _OpenGLCapabilities_instance():
    return OpenGLCapabilities()

lazy_static(OpenGLCapabilities, "instance", _OpenGLCapabilities_instance)

