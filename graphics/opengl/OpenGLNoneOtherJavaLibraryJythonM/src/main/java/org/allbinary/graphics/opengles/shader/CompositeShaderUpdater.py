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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.opengles.shader.ShaderUpdater import ShaderUpdater


@java_inherited_overloads
class CompositeShaderUpdater(ShaderUpdater):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("commonSeps", None)

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.commonSeps = CommonSeps.getInstance()
    

    @staticmethod
    def getInstance():
        return CompositeShaderUpdater.instanceC
    

    def __init__(self, uniformBlockArray, uniformArray, attributeArray, attributeHandleArray):
        CompositeShaderUpdater._java_defaults(self)
        super(CompositeShaderUpdater, self).__init__()
        CompositeShaderUpdater._init_fields(self)
    

    def onSurfaceCreated(self, gl, eglConfig, programHandle):
        from ab.javax.microedition.khronos.egl.EGLConfig import EGLConfig
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
    

    def onSurfaceDestroyed(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.egl.EGLConfig import EGLConfig
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps


def _CompositeShaderUpdater_instanceC():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return CompositeShaderUpdater(StringUtil.getInstance().getArrayInstance(), StringUtil.getInstance().getArrayInstance(), StringUtil.getInstance().getArrayInstance(), NullUtil.getInstance().NULL_INT_ARRAY)

lazy_static(CompositeShaderUpdater, "instanceC", _CompositeShaderUpdater_instanceC)

