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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLCapabilities(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.CUSTOM_GL_SURFACE_VIEW = True
        self.stringUtil = StringUtil.getInstance()
        self.initialized = False
        self.glVersionString = self.stringUtil.EMPTY_STRING
        self.glShaderVersionString = self.stringUtil.EMPTY_STRING
        self.shaderVersion = 0
        self.glRenderer = self.stringUtil.EMPTY_STRING
        self.glVendor = self.stringUtil.EMPTY_STRING
        self.glExtensions = self.stringUtil.EMPTY_STRING
        if "possiblyAccelerated" not in vars(self): self.possiblyAccelerated = False
        self.acceleratedString = self.stringUtil.EMPTY_STRING
        self.maxTextureSize = 64
        self.VERSION_1_0 = "1.0"
        self.VERSION_1_1 = "1.1"
        self.VERSION_2_0 = "2.0"
        self.VERSION_3_0 = "3.0"
        self.VERSION_3_1 = "3.1"
        self.VERSION_3_2 = "3.2"
        self.VERSION_HIGHER_THAN_EXISTS = "999.999"
        self.VERSION_UNK = "Unk"
        self.GL_EXT_GPU_SHADER_100 = "GL_ARB_shading_language_100"
        self.GL_EXT_GPU_SHADER4 = "GL_EXT_gpu_shader4"
        self.glVersion = self.glVersionString
        self.glInstanceVersion = self.VERSION_UNK
        if "glExtensionDrawTexture" not in vars(self): self.glExtensionDrawTexture = False
        if "glThreedDrawTexture" not in vars(self): self.glThreedDrawTexture = False
        if "glExtensionGPUShader4" not in vars(self): self.glExtensionGPUShader4 = False
        if "glExtensionGPUShader100" not in vars(self): self.glExtensionGPUShader100 = False
        if "vertexBufferObjectSupport" not in vars(self): self.vertexBufferObjectSupport = False
    

    @staticmethod
    def getInstance():
        return OpenGLCapabilities.instance
    

    def __init__(self):
        OpenGLCapabilities._init_fields(self)
    

    def isInitialized(self):
        return self.initialized
    

    def requireInitialization(self):
        pass
    

    @java_hints(gl="GL10")
    def initCapabilities(self, gl):
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.khronos.opengles.GL11 import GL11
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        from ab.org.allbinary.image.opengles.OpenGLESGL10ImageFactory import OpenGLESGL10ImageFactory
        from ab.org.allbinary.image.opengles.OpenGLESGL11VBOImageFactory import OpenGLESGL11VBOImageFactory
        from ab.org.allbinary.image.opengles.OpenGLImageSpecificFactory import OpenGLImageSpecificFactory
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        METHOD_NAME = "initGLCapabilities"
        try:
            features = Features.getInstance()
            openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
            openGLImageSpecificFactory = OpenGLImageSpecificFactory.getInstance()
            stringBuffer = StringMaker()
            self.glVersionString = gl.glGetString(GL10.GL_VERSION)
            GL_SHADING_LANGUAGE_VERSION = 0x8b8c
            fixedES = self.glVersionString is not None and (self.glVersionString.startswith("OpenGL ES-CM 1.") or self.glVersionString.startswith("OpenGL ES-CL 1.") or self.glVersionString.startswith("OpenGL ES 1."))
            self.glShaderVersionString = (None if fixedES else gl.glGetString(GL_SHADING_LANGUAGE_VERSION))
            if self.glShaderVersionString is None:
                self.glShaderVersionString = self.stringUtil.EMPTY_STRING
            try:
                if self.glShaderVersionString is not None and self.glShaderVersionString.find('.') >= 0:
                    startIndex = self.glShaderVersionString.rfind(' ')
                    if startIndex >= 0:
                        self.glShaderVersionString = java_substring(self.glShaderVersionString, (_jw if [_jw for _jw in (startIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                    self.shaderVersion = java_parse_int(self.glShaderVersionString.replace(CommonSeps.getInstance().PERIOD, StringUtil.getInstance().EMPTY_STRING), 10)
            except Exception as e:
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, METHOD_NAME, e)
            self.glRenderer = gl.glGetString(GL10.GL_RENDERER)
            self.glVendor = gl.glGetString(GL10.GL_VENDOR)
            self.glExtensions = gl.glGetString(GL10.GL_EXTENSIONS)
            if self.glExtensions.find(self.GL_EXT_GPU_SHADER_100) >= 0:
                self.glExtensionGPUShader100 = True
            else:
                self.glExtensionGPUShader100 = False
            if self.glExtensions.find(self.GL_EXT_GPU_SHADER4) >= 0:
                self.glExtensionGPUShader4 = True
            else:
                self.glExtensionGPUShader4 = False
            if self.glRenderer is None:
                self.glRenderer = self.stringUtil.EMPTY_STRING
            if self.glRenderer.lower().find("pixelflinger") >= 0:
                self.acceleratedString = "Probably Not for " + (self.glRenderer if self.glRenderer is not None else "null")
                self.possiblyAccelerated = False
            else:
                self.acceleratedString = "Probably for " + (self.glRenderer if self.glRenderer is not None else "null")
                self.possiblyAccelerated = True
            self.glExtensionDrawTexture = False
            if self.glVersionString is None:
                self.glVersionString = self.stringUtil.EMPTY_STRING
                self.glVersion = self.VERSION_UNK
            elif self.glVersionString.find(" 1.0") >= 0:
                self.glVersion = self.VERSION_1_0
            elif self.glVersionString.find(" 1.1") >= 0:
                self.glVersion = self.VERSION_1_1
            elif self.glVersionString.startswith("OpenGL ES 2.0"):
                self.glVersion = self.VERSION_2_0
            elif self.glVersionString.startswith("OpenGL ES 3.0"):
                self.glVersion = self.VERSION_3_0
            elif self.glVersionString.startswith("OpenGL ES 3.1"):
                self.glVersion = self.VERSION_3_1
            elif self.glVersionString.startswith("OpenGL ES 3.2"):
                self.glVersion = self.VERSION_3_2
            else:
                self.glVersion = self.VERSION_UNK
            if isinstance(gl, GL11):
                self.glInstanceVersion = self.VERSION_1_1
            elif isinstance(gl, GL10):
                self.glInstanceVersion = self.VERSION_1_0
            if self.glVendor is None:
                self.glVendor = self.stringUtil.EMPTY_STRING
            if self.glExtensions is None:
                self.glExtensions = self.stringUtil.EMPTY_STRING
            if self.possiblyAccelerated:
                PreLogUtil.put(unicode(StringMaker().append("VBO:?").appendboolean((self.glInstanceVersion == self.VERSION_1_1)).append("||").appendboolean(self.isExtension(openGLFeatureFactory.OPENGL_VERTEX_BUFFER_OBJECT))), self, METHOD_NAME)
                if (self.glInstanceVersion == self.VERSION_1_1 or self.isExtension(openGLFeatureFactory.OPENGL_VERTEX_BUFFER_OBJECT)):
                    if java_predicate(AndroidUtil, "isAndroid"):
                        PreLogUtil.put("VBO implementation was detected, but disabled by default for Android", self, METHOD_NAME)
                    else:
                        PreLogUtil.put("VBO implementation was detected, but disabled for now", self, METHOD_NAME)
            stringUtil = StringUtil.getInstance()
            if features.isDefault(openGLFeatureFactory.OPENGL_AUTO_SELECT):
                if self.vertexBufferObjectSupport:
                    openGLImageSpecificFactory.setImageFactory(OpenGLESGL11VBOImageFactory())
                else:
                    stringBuffer.append("OpenGL is on but ")
                    stringBuffer.append(stringUtil.toString(openGLFeatureFactory.OPENGL_DRAW_TEXTURE))
                    stringBuffer.append(" was not available")
                    PreLogUtil.put(unicode(stringBuffer), self, METHOD_NAME)
                    openGLImageSpecificFactory.setImageFactory(OpenGLESGL10ImageFactory())
            else:
                stringBuffer.append(stringUtil.toString(openGLFeatureFactory.OPENGL_AUTO_SELECT))
                stringBuffer.append(" is not on")
                PreLogUtil.put(unicode(stringBuffer), self, METHOD_NAME)
                openGLImageSpecificFactory.setImageFactory(OpenGLESGL10ImageFactory())
            maxTextureSizeArray = [0] * (1)
            gl.glGetIntegerv(GL10.GL_MAX_TEXTURE_SIZE, maxTextureSizeArray, 0)
            self.maxTextureSize = maxTextureSizeArray[0]
            self.initialized = True
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, METHOD_NAME, e)
    

    @java_hints(gameFeature="OpenGLFeature")
    def isExtension(self, gameFeature):
        index = self.glExtensions.find(gameFeature.getName())
        if index >= 0:
            return True
        else:
            return False
    

    def isGlExtensionDrawTexture(self):
        self.requireInitialization()
        return self.glExtensionDrawTexture
    

    def isGlExtensionGPUShader100(self):
        return self.glExtensionGPUShader100
    

    def isGlExtensionGPUShader4(self):
        self.requireInitialization()
        return self.glExtensionGPUShader4
    

    def getGlVersion(self):
        self.requireInitialization()
        return self.glVersion
    

    def getGlVersionString(self):
        self.requireInitialization()
        return self.glVersionString
    

    def getGlShaderVersion(self):
        self.requireInitialization()
        return self.glShaderVersionString
    

    def isGlThreedDrawTexture(self):
        self.requireInitialization()
        return self.glThreedDrawTexture
    

    def getGlRenderer(self):
        self.requireInitialization()
        return self.glRenderer
    

    def isVertexBufferObjectSupport(self):
        self.requireInitialization()
        return self.vertexBufferObjectSupport
    

    @java_hints(widthAndHeight="int")
    def isTextureSizeValid(self, widthAndHeight):
        self.requireInitialization()
        if self.maxTextureSize >= widthAndHeight:
            return True
        return False
    

    def toString(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        commonSeps = CommonSeps.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append("GL_VERSION: ")
        stringBuffer.append(self.glVersionString)
        stringBuffer.append(" GL_SHADING_LANGUAGE_VERSION: ")
        stringBuffer.append(self.glShaderVersionString)
        stringBuffer.append(" GL_RENDERER: ")
        stringBuffer.append(self.glRenderer)
        stringBuffer.append(" GL_VENDOR: ")
        stringBuffer.append(self.glVendor)
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(" Is Accelerated: ")
        stringBuffer.append(self.acceleratedString)
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(" VBO Support: ")
        stringBuffer.appendboolean(java_predicate(self, "isVertexBufferObjectSupport"))
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(" Max Texture Size: ")
        stringBuffer.appendint(self.maxTextureSize)
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(" GL_EXTENSIONS: ")
        try:
            tokenizer = Tokenizer(commonSeps.SPACE)
            list_ = tokenizer.getTokensFromString(self.glExtensions, BasicArrayListD())
            size = list_.size()
            for index in range(0, size):
                stringBuffer.append(commonSeps.NEW_LINE)
                stringBuffer.append(self.stringUtil.toString(list_.objectArray[index]))
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, commonStrings.TOSTRING, e)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.khronos.opengles.GL11 import GL11
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.image.opengles.OpenGLESGL10ImageFactory import OpenGLESGL10ImageFactory
# from org.allbinary.image.opengles.OpenGLESGL11VBOImageFactory import OpenGLESGL11VBOImageFactory
# from org.allbinary.image.opengles.OpenGLImageSpecificFactory import OpenGLImageSpecificFactory
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _OpenGLCapabilities_instance():
    return OpenGLCapabilities()

lazy_static(OpenGLCapabilities, "instance", _OpenGLCapabilities_instance)

