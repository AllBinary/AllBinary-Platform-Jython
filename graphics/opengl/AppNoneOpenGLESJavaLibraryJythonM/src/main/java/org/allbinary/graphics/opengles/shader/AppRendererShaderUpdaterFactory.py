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
# package org.allbinary.graphics.opengles.shader

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.opengles.shader.ShaderUpdater import ShaderUpdater


@java_inherited_overloads
class AppRendererShaderUpdaterFactory(ShaderUpdater):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("NULL_SHADER_COMPOSITE_ARRAY", None)
        vars(self).setdefault("shaderCompositeArray", None)
        vars(self).setdefault("shaderOpenGLProcessorArray", None)

    def _init_fields(self):
        self.NULL_SHADER_COMPOSITE_ARRAY = [None] * (0)
        self.shaderCompositeArray = self.NULL_SHADER_COMPOSITE_ARRAY
        self.shaderOpenGLProcessorArray = [None] * (0)

    def __init__(self):
        AppRendererShaderUpdaterFactory._java_defaults(self)
        super(AppRendererShaderUpdaterFactory, self).__init__()
        AppRendererShaderUpdaterFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AppRendererShaderUpdaterFactory.instanceC
    

    def getTestShaders(self):
        return self.shaderOpenGLProcessorArray
    

    @java_hints(object3d="object")
    def setShaderComposite(self, object3d):
        pass


def _AppRendererShaderUpdaterFactory_instanceC():
    return AppRendererShaderUpdaterFactory()

lazy_static(AppRendererShaderUpdaterFactory, "instanceC", _AppRendererShaderUpdaterFactory_instanceC)

