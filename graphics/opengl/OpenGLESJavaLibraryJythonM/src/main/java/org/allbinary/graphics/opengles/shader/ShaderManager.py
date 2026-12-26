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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ShaderManager(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.LOAD_SHADER = "loadShader"
        self.__VERSION__ = "__VERSION__"
        if "GL_VERTEX_SHADER" not in vars(self): self.GL_VERTEX_SHADER = 0
        if "GL_FRAGMENT_SHADER" not in vars(self): self.GL_FRAGMENT_SHADER = 0
    

    @staticmethod
    def getInstance():
        return ShaderManager.instance
    

    @java_hints(GL_VERTEX_SHADER="int", GL_FRAGMENT_SHADER="int")
    def __init__(self, GL_VERTEX_SHADER, GL_FRAGMENT_SHADER):
        ShaderManager._init_fields(self)
        self.GL_VERTEX_SHADER = GL_VERTEX_SHADER
        self.GL_FRAGMENT_SHADER = GL_FRAGMENT_SHADER
    

    @java_hints(gl="GL10", resource="str", shaderAsStringArray="list[str]", shaderType="int")
    def load(self, gl, resource, shaderAsStringArray, shaderType):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        return -1
    

    @java_hints(gl="GL10", resource="str", stringList="BasicArrayList", shaderType="int")
    def loadShader(self, gl, resource, stringList, shaderType):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return -1
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _ShaderManager_instance():
    return ShaderManager(-1, -1)

lazy_static(ShaderManager, "instance", _ShaderManager_instance)

