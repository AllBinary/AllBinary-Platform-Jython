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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.image.opengles.OpenGLImageFactory import OpenGLImageFactory


@java_inherited_overloads
class OpenGLESGL11ExtImageFactory(OpenGLImageFactory):

    def __init__(self):
        super(OpenGLESGL11ExtImageFactory, self).__init__()
    

    @java_hints(image="Image", bitmapFactory="PlatformBitmapBaseFactory", textureFactory="PlatformTextureBaseFactory")
    def getInstance(self, image, bitmapFactory, textureFactory):
        from ab.org.allbinary.image.opengles.OpenGLESGL11ExtImage import OpenGLESGL11ExtImage
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
        from ab.org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory
        return OpenGLESGL11ExtImage(image, bitmapFactory, textureFactory)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
# from org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory


