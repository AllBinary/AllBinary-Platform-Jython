# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLVersionValidator(object):
    instance = None

    def _init_fields(self):
        self.EGL_CONTEXT_CLIENT_VERSION_VALUE = -1

    def __init__(self):
        OpenGLVersionValidator._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OpenGLVersionValidator.instance
    

    def isGL31OrHigher(self):
        return False
    

    @java_hints(glVersionRequired="str")
    def isAvailable(self, glVersionRequired):
        return False
    

    @java_hints(shaderComposite="ShaderComposite", anyType="object")
    def setShaderComposite(self, shaderComposite, anyType):
        from ab.org.allbinary.graphics.opengles.shader.ShaderComposite import ShaderComposite
        pass
# from org.allbinary.graphics.opengles.shader.ShaderComposite import ShaderComposite


def _OpenGLVersionValidator_instance():
    return OpenGLVersionValidator()

lazy_static(OpenGLVersionValidator, "instance", _OpenGLVersionValidator_instance)

