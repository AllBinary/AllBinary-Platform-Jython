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
# package org.allbinary.image.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.lcdui.Image import Image
from ab.org.allbinary.image.opengles.OpenGLSurfaceChangedInterface import OpenGLSurfaceChangedInterface


#OpenGLESSWTJOGLImageJavaLibrary
@java_inherited_overloads
class OpenGLESImage(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Image, OpenGLSurfaceChangedInterface))
    NULL_OPENGL_IMAGE = None
    texture2dList = None
    TYPE = 4
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("textureFactory", None)
        vars(self).setdefault("openGLBitmap", None)
        vars(self).setdefault("imageProcessor", None)
        vars(self).setdefault("openGLESImageTranslate", None)
        vars(self).setdefault("openGLESImageProperties", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "textureFactory" not in vars(self): self.textureFactory = None
        if "openGLBitmap" not in vars(self): self.openGLBitmap = None
        self.imageProcessor = OpenGLESImageProcessor.getInstance()
        self.openGLESImageTranslate = OpenGLESImageTranslate.getInstance()
        self.openGLESImageProperties = OpenGLESImageProperties()
    

    @java_hints(image="Image", bitmapFactory="PlatformBitmapBaseFactory", textureFactory="PlatformTextureBaseFactory")
    def __init__(self, image, bitmapFactory, textureFactory):
        OpenGLESImage._java_defaults(self)
        from ab.org.allbinary.image.opengles.OpenGLImageCacheFactory import OpenGLImageCacheFactory
        from ab.javax.microedition.lcdui.OpenGLESPostLoadPlatformImage import OpenGLESPostLoadPlatformImage
        from ab.javax.microedition.lcdui.PostLoadImageProcessor import PostLoadImageProcessor
        from ab.org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
        from ab.org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory
        super(OpenGLESImage, self).__init__(image.getName(), PostLoadImageProcessor.NULL_POST_LOAD_IMAGE_PROCESSOR)
        OpenGLESImage._init_fields(self)
        self.openGLBitmap = bitmapFactory.createBitmap(image)
        self.textureFactory = textureFactory
        OpenGLImageCacheFactory.getInstance().init(self)
        self.platformImage = OpenGLESPostLoadPlatformImage.getInstance()
    

    def getHeight(self):
        return int((self.openGLBitmap.getHeight() * self.openGLESImageProperties.scaleY2))
    

    def getWidth(self):
        return int((self.openGLBitmap.getWidth() * self.openGLESImageProperties.scaleX2))
    

    # throws Exception
    @java_hints(gl="GL")
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    @java_hints(gl="GL10")
    def initTexture(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        if not (OpenGLESImage.texture2dList.contains(self)):
            OpenGLESImage.texture2dList.add(self)
            textures = [0] * (1)
            gl.glEnable(GL10.GL_TEXTURE_2D)
            if self.openGLESImageProperties.textureID != -1:
                textures[0] = self.openGLESImageProperties.textureID
                gl.glDeleteTextures(1, textures, 0)
            gl.glGenTextures(1, textures, 0)
            self.openGLESImageProperties.textureID = textures[0]
            gl.glBindTexture(GL10.GL_TEXTURE_2D, self.openGLESImageProperties.textureID)
            gl.glTexParameterf(GL10.GL_TEXTURE_2D, GL10.GL_TEXTURE_MIN_FILTER, GL10.GL_NEAREST)
            gl.glTexParameterf(GL10.GL_TEXTURE_2D, GL10.GL_TEXTURE_WRAP_S, GL10.GL_CLAMP_TO_EDGE)
            gl.glTexParameterf(GL10.GL_TEXTURE_2D, GL10.GL_TEXTURE_WRAP_T, GL10.GL_CLAMP_TO_EDGE)
            return True
        return False
    

    @java_hints(gl="GL10", viewHeight="int", x_src="float", y_src="float", width="float", height="float", x="int", y="int", z="int")
    def drawRegion(self, gl, viewHeight, x_src, y_src, width, height, x, y, z):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
    

    @java_hints(gl="GL10", x="int", y="int", z="int")
    def draw(self, gl, x, y, z):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
    

    def getType(self):
        return OpenGLESImage.TYPE
    

    def toString(self):
        from ab.org.allbinary.graphics.GraphicsStrings import GraphicsStrings
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        graphicsStrings = GraphicsStrings.getInstance()
        return unicode(StringMaker().append(self.getName()).append(java_super_call(super(OpenGLESImage, self), "toString")).append(graphicsStrings.OPACITY).appendfloat(self.openGLESImageProperties.alphaf))

    def __str__(self):
        return self.toString()
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.NullImage import NullImage
# from javax.microedition.lcdui.OpenGLESPostLoadPlatformImage import OpenGLESPostLoadPlatformImage
# from javax.microedition.lcdui.PostLoadImageProcessor import PostLoadImageProcessor
# from org.allbinary.graphics.GraphicsStrings import GraphicsStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase
# from org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
# from org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.image.opengles.OpenGLESImageProcessor import OpenGLESImageProcessor
from ab.org.allbinary.image.opengles.OpenGLESImageTranslate import OpenGLESImageTranslate
from ab.org.allbinary.image.opengles.OpenGLESImageProperties import OpenGLESImageProperties


def _OpenGLESImage_NULL_OPENGL_IMAGE():
    from ab.javax.microedition.lcdui.NullImage import NullImage
    from ab.org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
    from ab.org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory
    return OpenGLESImage(NullImage.NULL_IMAGE, PlatformBitmapBaseFactory.NULL_PLATFORM_BITMAP_BASE_FACTORY, PlatformTextureBaseFactory.NULL_PLATFORM_TEXTURE_BASE_FACTORY)

lazy_static(OpenGLESImage, "NULL_OPENGL_IMAGE", _OpenGLESImage_NULL_OPENGL_IMAGE)

def _OpenGLESImage_texture2dList():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(OpenGLESImage, "texture2dList", _OpenGLESImage_texture2dList)

