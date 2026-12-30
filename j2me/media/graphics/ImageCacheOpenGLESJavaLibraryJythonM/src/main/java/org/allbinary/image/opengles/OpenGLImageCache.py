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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.image.ImageCache import ImageCache


#ImageCacheOpenGLESJavaLibrary
@java_inherited_overloads
class OpenGLImageCache(ImageCache):
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("imageCache", None)
        vars(self).setdefault("preResourceImageUtil", None)
        vars(self).setdefault("gl", None)
        vars(self).setdefault("lock", None)
        vars(self).setdefault("list_", None)
        vars(self).setdefault("renderer", None)

    def _init_fields(self):
        from ab.org.allbinary.device.NullGL10 import NullGL10
        from ab.org.allbinary.graphics.opengles.renderer.AllBinaryRendererBase3 import AllBinaryRendererBase3
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
        from ab.org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.imageCache = ImageCacheFactory.getInstance()
        self.preResourceImageUtil = PreResourceImageUtil.getInstance()
        self.gl = NullGL10.NULL_GL10
        self.lock = SynchObject()
        self.list_ = BasicArrayListD()
        self.renderer = AllBinaryRendererBase3()
    

    def __init__(self):
        OpenGLImageCache._java_defaults(self)
        super(OpenGLImageCache, self).__init__()
        OpenGLImageCache._init_fields(self)
    

    @java_hints(renderer="object")
    def addListener(self, renderer):
        from ab.org.allbinary.graphics.opengles.renderer.AllBinaryRendererBase3 import AllBinaryRendererBase3
        self.renderer = renderer
    

    # throws Exception
    @java_hints(gl="GL10")
    def update(self, gl):
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        self.gl = gl
        with java_monitor(self.lock):
            for index in range((_jw if [_jw for _jw in (self.list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                openGLESImage = (self.list_.objectArray[index])
                if openGLESImage is not OpenGLESImage.NULL_OPENGL_IMAGE:
                    openGLESImage.set(gl)
    

    # throws Exception
    @java_hints(caller="str", width="int", height="int")
    def createImage(self, caller, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        textureSize = width
        if height > width:
            textureSize = height
        while ((textureSize % 4 if textureSize >= 0 else -(-textureSize % 4))) != 0:
            textureSize = textureSize + 1 if textureSize != 2147483647 else -2147483648
        width = textureSize
        height = textureSize
        image2 = self.imageCache.get(caller, width, height)
        image = self.preResourceImageUtil.encapsulate(image2)
        with java_monitor(self.lock):
            if image is not NullImage.NULL_IMAGE:
                self.list_.add(image)
        return image
    

    # throws Exception
    @java_hints(key="object", inputStream="InputStream")
    def createImageFromInputStream(self, key, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        cachedImage = self.imageCache.getWithKey(key)
        image = self.preResourceImageUtil.encapsulate(cachedImage)
        with java_monitor(self.lock):
            if image is not NullImage.NULL_IMAGE:
                self.list_.add(image)
        return image
    

    def getGlP(self):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        return self.gl
    

    @java_hints(image="Image")
    def init(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        try:
            with java_monitor(self.lock):
                if self.list_.contains(image):
                    raise RuntimeError()
                self.list_.add(image)
            self.renderer.add(image)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
# from java.io.InputStream import InputStream
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.device.NullGL10 import NullGL10
# from org.allbinary.graphics.opengles.renderer.AllBinaryRendererBase3 import AllBinaryRendererBase3
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.image.ImageCacheFactory import ImageCacheFactory
# from org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
# from org.allbinary.thread.SynchObject import SynchObject


