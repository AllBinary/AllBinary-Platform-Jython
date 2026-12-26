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
class CompositeShaderUpdater(ShaderUpdater):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("shaderStrings", None)
        vars(self).setdefault("uniformBlockHandleArray", None)
        vars(self).setdefault("uniformBlockArray", None)
        vars(self).setdefault("uniformHandleArray", None)
        vars(self).setdefault("uniformArray", None)
        vars(self).setdefault("attributeHandleArray", None)
        vars(self).setdefault("attributeArray", None)

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.commonSeps = CommonSeps.getInstance()
        self.shaderStrings = ShaderStrings.getInstance()
        if "uniformBlockHandleArray" not in vars(self): self.uniformBlockHandleArray = None
        if "uniformBlockArray" not in vars(self): self.uniformBlockArray = None
        if "uniformHandleArray" not in vars(self): self.uniformHandleArray = None
        if "uniformArray" not in vars(self): self.uniformArray = None
        if "attributeHandleArray" not in vars(self): self.attributeHandleArray = None
        if "attributeArray" not in vars(self): self.attributeArray = None
    

    @staticmethod
    def getInstance():
        return CompositeShaderUpdater.instanceC
    

    @java_hints(uniformBlockArray="list[str]", uniformArray="list[str]", attributeArray="list[str]", attributeHandleArray="list[int]")
    def __init__(self, uniformBlockArray, uniformArray, attributeArray, attributeHandleArray):
        CompositeShaderUpdater._java_defaults(self)
        super(CompositeShaderUpdater, self).__init__()
        CompositeShaderUpdater._init_fields(self)
        self.uniformBlockArray = uniformBlockArray
        self.uniformBlockHandleArray = [0] * (len(self.uniformBlockArray))
        self.uniformArray = uniformArray
        self.uniformHandleArray = [0] * (len(self.uniformArray))
        self.attributeArray = attributeArray
        self.attributeHandleArray = attributeHandleArray
    

    @java_hints(gl="GL10", eglConfig="EGLConfig", programHandle="int")
    def onSurfaceCreated(self, gl, eglConfig, programHandle):
        from ab.javax.microedition.khronos.egl.EGLConfig import EGLConfig
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
    

    @java_hints(gl="GL10")
    def onSurfaceDestroyed(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.egl.EGLConfig import EGLConfig
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
from ab.org.allbinary.graphics.opengles.shader.ShaderStrings import ShaderStrings


def _CompositeShaderUpdater_instanceC():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return CompositeShaderUpdater(StringUtil.getInstance().getArrayInstance(), StringUtil.getInstance().getArrayInstance(), StringUtil.getInstance().getArrayInstance(), NullUtil.getInstance().NULL_INT_ARRAY)

lazy_static(CompositeShaderUpdater, "instanceC", _CompositeShaderUpdater_instanceC)

