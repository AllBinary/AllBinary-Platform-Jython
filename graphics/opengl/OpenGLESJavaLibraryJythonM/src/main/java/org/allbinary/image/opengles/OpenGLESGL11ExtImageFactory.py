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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.image.opengles.OpenGLImageFactory import OpenGLImageFactory


@java_inherited_overloads
class OpenGLESGL11ExtImageFactory(OpenGLImageFactory):

    def __init__(self):
        super(OpenGLESGL11ExtImageFactory, self).__init__()
    

    def getInstance(self, image, bitmapFactory, textureFactory):
        from ab.org.allbinary.image.opengles.OpenGLESGL11ExtImage import OpenGLESGL11ExtImage
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
        from ab.org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory
        return OpenGLESGL11ExtImage(image, bitmapFactory, textureFactory)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
# from org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory


