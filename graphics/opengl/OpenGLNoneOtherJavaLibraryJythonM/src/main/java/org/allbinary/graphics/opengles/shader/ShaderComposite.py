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


class ShaderComposite(object):

    def _init_fields(self):
        from ab.org.allbinary.graphics.opengles.NullOpenGLProcessorFactory import NullOpenGLProcessorFactory
        if "disableProgramShaderOpenGLProcessor" not in vars(self): self.disableProgramShaderOpenGLProcessor = None
        if "requiresOpenGLVersion" not in vars(self): self.requiresOpenGLVersion = None
        if "shaderArray" not in vars(self): self.shaderArray = None
        if "shaderInitializer" not in vars(self): self.shaderInitializer = None
        if "compositeShaderUpdater" not in vars(self): self.compositeShaderUpdater = None
        if "modelViewProjection" not in vars(self): self.modelViewProjection = None
        if "colorOpenGLProcessor" not in vars(self): self.colorOpenGLProcessor = None
        if "vertexOpenGLProcessor" not in vars(self): self.vertexOpenGLProcessor = None
        self.useProgramShaderOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.shaderMatrixOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.colorEnableVertexAttribArrayOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.normalEnableVertexAttribArrayOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.vertexEnableVertexAttribArrayOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.textureEnableVertexAttribArrayOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.colorDisableVertexAttribArrayOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.normalDisableVertexAttribArrayOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.vertexDisableVertexAttribArrayOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.textureDisableVertexAttribArrayOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.uniformLightPositionOpenGLProcessor = NullOpenGLTextureProcessor.getInstance()
        self.uniformLightColorOpenGLProcessor = NullOpenGLTextureProcessor.getInstance()
        self.uniformCameraPositionOpenGLProcessor = NullOpenGLTextureProcessor.getInstance()
        self.uniformTextureUnitOpenGLProcessor = NullOpenGLTextureProcessor.getInstance()
        if "programHandle" not in vars(self): self.programHandle = 0
    

    @java_hints(requiresOpenGLVersion="str", shaderArray="list[Shader]", compositeShaderUpdater="CompositeShaderUpdater", shaderInitializer="ShaderInitializer", modelViewProjection="ModelViewProjection", colorOpenGLProcessor="OpenGLProcessor", vertexOpenGLProcessor="OpenGLProcessor", disableProgramShaderOpenGLProcessor="OpenGLProcessor")
    def __init__(self, requiresOpenGLVersion, shaderArray, compositeShaderUpdater, shaderInitializer, modelViewProjection, colorOpenGLProcessor, vertexOpenGLProcessor, disableProgramShaderOpenGLProcessor):
        from ab.org.allbinary.graphics.opengles.OpenGLProcessor import OpenGLProcessor
        ShaderComposite._init_fields(self)
        self.requiresOpenGLVersion = requiresOpenGLVersion
        self.shaderArray = shaderArray
        self.shaderInitializer = shaderInitializer
        self.compositeShaderUpdater = compositeShaderUpdater
        self.modelViewProjection = modelViewProjection
        self.colorOpenGLProcessor = colorOpenGLProcessor
        self.vertexOpenGLProcessor = vertexOpenGLProcessor
        self.disableProgramShaderOpenGLProcessor = disableProgramShaderOpenGLProcessor
    

    @java_hints(gl="GL10")
    def init(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.programHandle = self.shaderInitializer.init(gl, self.shaderArray, StringUtil.getInstance().getArrayInstance())
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.graphics.opengles.NullOpenGLProcessorFactory import NullOpenGLProcessorFactory
# from org.allbinary.graphics.opengles.OpenGLProcessor import OpenGLProcessor
# from org.allbinary.logic.string.StringUtil import StringUtil
from ab.org.allbinary.graphics.opengles.shader.NullOpenGLTextureProcessor import NullOpenGLTextureProcessor


