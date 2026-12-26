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
# package org.allbinary.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ImageCacheBaseJavaLibrary - J2ME
class ImageFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ImageFactory.instance
    

    # throws Exception
    @java_hints(url="str")
    def createImageUrl(self, url):
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImage(url)
    

    # throws Exception
    @java_hints(caller="str", width="int", height="int")
    def createImage(self, caller, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.MIDPUtil import MIDPUtil
        return MIDPUtil.getInstance().createImageWH(width, height)
    

    # throws Exception
    @java_hints(key="object", inputStream="InputStream")
    def createImageFromInputStream_j2(self, key, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.MIDPUtil import MIDPUtil
        image = MIDPUtil.getInstance().createImageFromInputStream(inputStream)
        return image
    

    # throws Exception
    @java_hints(inputStream="InputStream")
    def createImageFromInputStream_j1(self, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.MIDPUtil import MIDPUtil
        return MIDPUtil.getInstance().createImageFromInputStream(inputStream)

    def createImageFromInputStream(self, *args):
        implementation = ImageFactory.__dict__.get("createImageFromInputStream_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImageFactory)(*args)
        return super(ImageFactory, self).createImageFromInputStream(*args)
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.MIDPUtil import MIDPUtil


def _ImageFactory_instance():
    return ImageFactory()

lazy_static(ImageFactory, "instance", _ImageFactory_instance)

