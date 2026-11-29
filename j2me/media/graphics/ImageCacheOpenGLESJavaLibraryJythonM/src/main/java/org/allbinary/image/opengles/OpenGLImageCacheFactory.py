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

from ab.java.lang.JavaRuntimeStatic import lazy_static


#ImageCacheOpenGLESJavaLibrary
class OpenGLImageCacheFactory(object):
    IMAGE_CACHE = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.image.ImageCache import ImageCache
        return OpenGLImageCacheFactory.IMAGE_CACHE
    

    @staticmethod
    def init():
        pass
# from org.allbinary.image.ImageCache import ImageCache


def _OpenGLImageCacheFactory_IMAGE_CACHE():
    from ab.org.allbinary.image.opengles.OpenGLImageCache import OpenGLImageCache
    from ab.org.allbinary.image.ImageCache import ImageCache
    return OpenGLImageCache()

lazy_static(OpenGLImageCacheFactory, "IMAGE_CACHE", _OpenGLImageCacheFactory_IMAGE_CACHE)

