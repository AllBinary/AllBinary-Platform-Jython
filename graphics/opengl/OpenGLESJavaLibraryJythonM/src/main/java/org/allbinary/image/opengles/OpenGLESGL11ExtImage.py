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
from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage


#Many devices don't support this even though it is supposed to
@java_inherited_overloads
class OpenGLESGL11ExtImage(OpenGLESImage):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("a", 0)
        vars(self).setdefault("rectangle", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "a" not in vars(self): self.a = 0
        if "rectangle" not in vars(self): self.rectangle = None
    

    @java_hints(image="Image", bitmapFactory="PlatformBitmapBaseFactory", textureFactory="PlatformTextureBaseFactory")
    def __init__(self, image, bitmapFactory, textureFactory):
        OpenGLESGL11ExtImage._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
        from ab.org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory
        super(OpenGLESGL11ExtImage, self).__init__(image, bitmapFactory, textureFactory)
        OpenGLESGL11ExtImage._init_fields(self)
        self.onDisplayChangeEvent(DisplayInfoSingleton.getInstance().displayChangeEvent)
        self.rectangle = [0, self.getHeight(), self.getWidth(), -self.getHeight()]
    

    @java_hints(displayChangeEvent="DisplayChangeEvent")
    def onDisplayChangeEvent(self, displayChangeEvent):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        try:
            self.logUtil.putF(self.commonStrings.START, self, "onResize")
            self.a = DisplayInfoSingleton.getInstance().getLastHeight() - self.getHeight()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onResize", e)
    

    @java_hints(gl="GL")
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.khronos.opengles.GL11 import GL11
        from ab.javax.microedition.khronos.opengles.GL11Ext import GL11Ext
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.opengles.OpenGLLogUtil import OpenGLLogUtil
        self.onDisplayChangeEvent(DisplayInfoSingleton.getInstance().displayChangeEvent)
        gl11 = gl
        if java_super_call(super(OpenGLESGL11ExtImage, self), "initTexture", gl11):
            self.textureFactory.load(gl11, GL10.GL_TEXTURE_2D, 0, self, 0, True)
            gl11.glTexParameteriv(GL10.GL_TEXTURE_2D, GL11Ext.GL_TEXTURE_CROP_RECT_OES, self.rectangle, 0)
            gl11.glDisable(GL10.GL_TEXTURE_2D)
            OpenGLLogUtil.getInstance().logError(gl11, self)
    

    @java_hints(gl="GL10", x="int", y="int", z="int")
    def draw(self, gl, x, y, z):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.khronos.opengles.GL11Ext import GL11Ext
        gl.glEnable(GL10.GL_TEXTURE_2D)
        gl.glBindTexture(GL10.GL_TEXTURE_2D, self.openGLESImageProperties.textureID)
        gl11Ext = gl
        gl11Ext.glDrawTexfOES(float(x), float(((_jw if [_jw for _jw in (self.a - y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))), float(z), float(self.getWidth()), float(self.getHeight()))
        gl.glDisable(GL10.GL_TEXTURE_2D)
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.khronos.opengles.GL11 import GL11
# from javax.microedition.khronos.opengles.GL11Ext import GL11Ext
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.graphics.opengles.OpenGLLogUtil import OpenGLLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
# from org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory


